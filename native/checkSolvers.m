function difference = checkSolvers()
%CHECKSOLVERS Exercise slow and fast displays with two native integrators.
m = buildDisplay();
cfg = getconfigset(m,'active');
cmd = [1 1;0 1;1 0;0 0;0 0];
difference = zeros(1,3);
pairs = [0.25 3; 1 1; 3 0.25];
for k = 1:3
    cfg.SolverType = 'ode15s';
    a = runDisplay(m,cmd,pairs(k,:),0.5);
    cfg.SolverType = 'ode45';
    b = runDisplay(m,cmd,pairs(k,:),0.5);
    difference(k) = max(abs(a-b),[],'all');
end
assert(all(isfinite(difference) & difference<2e-7));
fprintf('Solver differences %.10g %.10g %.10g\n',difference);
end
