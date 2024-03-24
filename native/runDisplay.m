function states = runDisplay(template,commands,lag,dt)
%RUNDISPLAY Integrate constant inputs, carrying both hidden and visible levels.
validateattributes(commands,{'double'},{'real','finite','binary','2d','ncols',2,'nonempty'});
validateattributes(lag,{'double'},{'real','finite','positive','size',[1 2]});
validateattributes(dt,{'double'},{'real','finite','positive','scalar'});
m = copyobj(template);
cfg = getconfigset(m,'active');
cfg.StopTime = dt;
names = {'driveA','driveB','lagA','lagB','gauge','needle','lampA','lampB'};
indices = zeros(1,8);
for i = 1:8
    index = find(strcmp({m.Parameters.Name},names{i}));
    assert(isscalar(index),'Expected one parameter named %s',names{i});
    indices(i) = index;
end
levels = zeros(1,4);
states = zeros(size(commands,1),4);
for k = 1:size(commands,1)
    values = [commands(k,:), lag, levels];
    for i = 1:8
        m.Parameters(indices(i)).Value = values(i);
    end
    [t,x,logged] = sbiosimulate(m);
    [present,cols] = ismember(names(5:8),logged);
    assert(all(present) && abs(t(end)-dt)<=1e-10*dt,'Incomplete integration');
    assert(max(abs(x(1,cols)-levels))<1e-9,'State reset at boundary');
    levels = x(end,cols);
    assert(all(isfinite(levels)),'Nonfinite display');
    states(k,:) = levels;
end
end
