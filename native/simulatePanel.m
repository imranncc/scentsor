function result = simulatePanel()
%SIMULATEPANEL Derive all states from commands without reference outputs.
model = buildDisplay();
cases = nativeCases();
groups = cell(size(cases,1),1);
for j = 1:numel(groups)
    sequence = cases{j,2}';
    assert(all(ismember(sequence,'-AB+')));
    bits = double([ismember(sequence,'A+'),ismember(sequence,'B+')]);
    lag = [cases{j,3:4}];
    dt = cases{j,5};
    levels = runDisplay(model,bits,lag,dt);
    n = size(levels,1);
    block = [(0:n-1)',repmat([dt,lag],n,1),bits,levels];
    groups{j} = [table(repmat(string(cases{j,1}),n,1),'VariableNames',{'scenario'}), ...
        array2table(block,'VariableNames',{'tick','dt','lagA','lagB','switchA','switchB',...
        'gauge','needle','lampA','lampB'})];
end
result = vertcat(groups{:});
end
