function checkProject()
folder = tempname;
mkdir(folder);
cleanup = onCleanup(@() rmdir(folder,'s'));
file = saveDisplay(folder);
loaded = sbioloadproject(file);
assert(isequal(fieldnames(loaded),{'displayModel'}));
assert(strcmp(loaded.displayModel.Name,'HiddenSwitches'));
cmd = [1 0;0 1;1 1;0 0];
a = runDisplay(buildDisplay(),cmd,[0.5 2],1);
b = runDisplay(loaded.displayModel,cmd,[0.5 2],1);
assert(max(abs(a-b),[],'all')<1e-10);
refused = false;
try
    saveDisplay(folder);
catch exception
    refused = strcmp(exception.identifier,'Display:Exists');
end
assert(refused,'Existing file protection failed');
fprintf('Project reload difference %.10g\n',max(abs(a-b),[],'all'));
end
