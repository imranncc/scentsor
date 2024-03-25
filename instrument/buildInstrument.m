function m = buildInstrument()
%BUILDINSTRUMENT An abstract signed gauge with negative feedback and a soft limiter.
m = sbiomodel('FeedbackDisplay');
keys = {'command','tauX','tauY','loopGain','limiter','tauZ'};
values = [1 0.5 2 0.8 2 0.5];
for k = 1:numel(keys)
    addparameter(m,keys{k},values(k));
end
addparameter(m,'internalGauge',0,'ConstantValue',false);
addparameter(m,'pointer',0,'ConstantValue',false);
addparameter(m,'screen',0,'ConstantValue',false);
addrule(m,'internalGauge = (command - internalGauge - loopGain*pointer)/tauX','rate');
addrule(m,'pointer = (internalGauge - pointer)/tauY','rate');
addrule(m,'screen = (pointer/sqrt(1+(limiter*pointer)^2) - screen)/tauZ','rate');
cs = getconfigset(m,'active');
cs.SolverType = 'ode15s';
cs.SolverOptions.AbsoluteTolerance = 1e-11;
cs.SolverOptions.RelativeTolerance = 1e-9;
cs.RuntimeOptions.StatesToLog = m.Parameters(7:9);
cs.StopTime = 8;
end
