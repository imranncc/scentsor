function file = saveInstrument(folder)
%SAVEINSTRUMENT Save only the new signed display, never a global workspace.
assert(isfolder(folder),'Missing output folder');
file = fullfile(folder,'FeedbackDisplay.sbproj');
assert(~isfile(file),'Instrument:Exists','Refusing to overwrite a project');
feedbackDisplay = buildInstrument(); %#ok<NASGU>
sbiosaveproject(file,'feedbackDisplay');
end
