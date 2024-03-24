function model = buildDisplay()
%BUILDDISPLAY Create a dimensionless, four-state display in SimBiology.
model = sbiomodel('HiddenSwitches');
addparameter(model,'driveA',1);
addparameter(model,'driveB',0);
addparameter(model,'lagA',1);
addparameter(model,'lagB',2);
states = {'gauge','needle','lampA','lampB'};
for k = 1:numel(states)
    addparameter(model,states{k},0,'ConstantValue',false);
end
addrule(model,'gauge = (driveA - gauge)/lagA','rate');
addrule(model,'needle = (gauge - needle)/lagB','rate');
addrule(model,'lampA = (driveA - lampA)/lagA','rate');
addrule(model,'lampB = (driveB - lampB)/lagB','rate');
cs = getconfigset(model,'active');
cs.StopTime = 1;
cs.SolverType = 'ode15s';
cs.SolverOptions.AbsoluteTolerance = 1e-11;
cs.SolverOptions.RelativeTolerance = 1e-9;
cs.RuntimeOptions.StatesToLog = model.Parameters(5:8);
end
