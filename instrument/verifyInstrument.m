function rows = verifyInstrument(folder)
%VERIFYINSTRUMENT Rebuild and check an independent export in a new folder.
assert(~isfolder(folder) && ~isfile(folder),'Instrument:Exists','Use a new directory');
mkdir(folder);
file = saveInstrument(folder);
s = sbioloadproject(file);
assert(isequal(fieldnames(s),{'feedbackDisplay'}));
m = s.feedbackDisplay;
assert(strcmp(m.Name,'FeedbackDisplay'));
a = sweepInstrument(m,[0.25 1 0.75],[1 -1 0],[1 2 0.8 2 0.5]);
cs = getconfigset(m,'active');
cs.SolverType = 'ode45';
b = sweepInstrument(m,[0.25 1 0.75],[1 -1 0],[1 2 0.8 2 0.5]);
difference = max(abs(a-b),[],'all');
assert(difference<2e-7);
fprintf('Reloaded two-solver difference %.10g\n',difference);
checkInstrument();
checkIntervals();
rows = runGrid();
checkGrid(rows);
checkOrientation(rows);
checkDesign(rows);
writetable(rows,fullfile(folder,'grid.csv'));
end
