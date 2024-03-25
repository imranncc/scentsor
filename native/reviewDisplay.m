function result = reviewDisplay()
%REVIEWDISPLAY Run the native verification suite without touching stored data.
checkDisplay();
checkSchedule();
checkProject();
result = simulatePanel();
checkPanel(result);
checkParity(result);
checkPeak();
checkSolvers();
fprintf('All native checks passed. No existing project was opened.\n');
end
