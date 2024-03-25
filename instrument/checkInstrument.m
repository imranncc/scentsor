function checkInstrument()
m = buildInstrument();
assert(isempty(m.Species) && isempty(m.Reactions) && numel(m.Rules)==3);
cs = getconfigset(m,'active');
cs.StopTime = 80;
[t,x,names] = sbiosimulate(m);
assert(isequal(names(:),{'internalGauge';'pointer';'screen'}));
assert(abs(t(end)-80)<1e-10 && all(x(1,:)==0));
q = 1/1.8;
expected = [q q q/sqrt(1+4*q^2)];
delta = max(abs(x(end,:)-expected));
assert(delta<1e-7);
fprintf('Equilibrium error %.10g\n',delta);
end
