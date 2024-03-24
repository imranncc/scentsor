function file = saveDisplay(folder)
%SAVEDISPLAY Export exactly one new model to a previously unused file.
assert(isfolder(folder),'Choose an existing local output directory');
file = fullfile(folder,'HiddenSwitches.sbproj');
assert(~isfile(file),'Display:Exists','Refusing to replace an existing project');
displayModel = buildDisplay(); %#ok<NASGU>
sbiosaveproject(file,'displayModel');
end
