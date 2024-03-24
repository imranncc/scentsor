function errors = verifyParity(t)
%VERIFYPARITY Match row keys and inputs before comparing any output.
if nargin==0
    t = simulatePanel();
end
ref = readtable(fullfile(fileparts(mfilename('fullpath')),'reference.csv'),'TextType','string');
assert(isequal(t.Properties.VariableNames,ref.Properties.VariableNames));
assert(isequal(t(:,1:7),ref(:,1:7)),'Display:Keys','Scenario or command drift');
errors = max(abs(t{:,8:11}-ref{:,8:11}),[],1,'includemissing');
assert(all(isfinite(errors) & errors<2e-7),'Display:Parity','State mismatch');
end
