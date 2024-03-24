function checkPanel(t)
if nargin==0
    t = simulatePanel();
end
assert(height(t)==64 && numel(unique(t.scenario))==8);
assert(all(isfinite(t{:,8:11}),'all'));
assert(all(t{t.scenario=="idle",8:11}==0,'all'));
a = t(t.scenario=="pulse",:);
b = t(t.scenario=="reverse",:);
assert(max(abs(a.needle-b.needle))<2e-7);
assert(max(abs(a.gauge-b.gauge))>0.2);
left = t{t.scenario=="relay",10:11};
right = t{t.scenario=="mirror",[11 10]};
assert(max(abs(left-right),[],'all')<2e-7);
fprintf('Pulse vs reverse peak gauge difference %.10g\n',max(abs(a.gauge-b.gauge)));
end
