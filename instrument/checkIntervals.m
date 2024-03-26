function checkIntervals()
model = buildInstrument();
settings = [0.5 2 0.8 2 0.5];
a = sweepInstrument(model,[0.75 1],[1 -1],settings);
b = sweepInstrument(model,[0.25 0.5 0.5 0.5],[1 1 -1 -1],settings);
delta = max(abs(a-b([2 4],:)),[],'all');
assert(delta<2e-7 && a(2,2)<0);
assert(isequal(a(:,1),[0.75;1.75]));
assert(all([model.Parameters(7:9).Value]==0));
fprintf('Equivalent split interval difference %.10g\n',delta);
end
