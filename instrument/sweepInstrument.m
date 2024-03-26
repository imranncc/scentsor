function trace = sweepInstrument(template,widths,inputs,settings)
%SWEEPINSTRUMENT Carry the continuous state across unequal held intervals.
validateattributes(widths,{'double'},{'row','finite','real','nonempty','>=',0.05,'<=',2});
validateattributes(inputs,{'double'},{'row','numel',numel(widths),'real','finite','>=',-1,'<=',1});
validateattributes(settings,{'double'},{'size',[1 5],'finite','real'});
assert(all(settings >= [0.2 0.2 0 0 0.2] & settings <= [6 6 2 4 6]),'Bad settings');
model = copyobj(template);
cs = getconfigset(model,'active');
keys = {'command','tauX','tauY','loopGain','limiter','tauZ','internalGauge','pointer','screen'};
[present,indices] = ismember(keys,{model.Parameters.Name});
assert(all(present),'Incorrect template');
trace = zeros(numel(widths),4);
trace(:,1) = cumsum(widths(:));
state = [0 0 0];
for i = 1:numel(widths)
    cs.StopTime = widths(i);
    values = [inputs(i) settings state];
    for k = 1:numel(keys)
        model.Parameters(indices(k)).Value = values(k);
    end
    [t,x,logged] = sbiosimulate(model);
    [present,columns] = ismember(keys(7:9),logged);
    assert(all(present) && abs(t(end)-widths(i))<1e-10);
    assert(max(abs(x(1,columns)-state))<1e-9);
    state = x(end,columns);
    assert(all(isfinite(state)));
    trace(i,2:4) = state;
end
end
