function checkDesign(rows)
%CHECKDESIGN Delete each slot explicitly instead of sorting pairwise distances.
if nargin==0
    rows = readtable('grid.csv','TextType','string');
end
block = rows(string(rows.experiment)=="reverse",:);
assert(isequal(block.setting,repelem((0:19)',12)));
assert(isequal(block.segment,repmat((0:11)',20,1)));
z = reshape(block.screen,12,20)';
x = reshape(block.gauge,12,20)';
pairs = nchoosek(1:12,2);
settings = nchoosek(1:20,2);
score = zeros(size(pairs,1),1);
for i = 1:numel(score)
    signals = [z(:,[3 7 12]) x(:,pairs(i,:))];
    delta = abs(signals(settings(:,1),:)-signals(settings(:,2),:));
    worst = inf;
    for k = 1:5
        worst = min(worst,min(max(delta(:,(1:5)~=k),[],2)));
    end
    score(i) = worst;
end
best = max(score);
ties = find(abs(score-best)<1e-8);
assert(numel(ties)==44 && isequal(pairs(ties(1),:),[1 3]));
assert(abs(best-0.005060951256067481)<2e-7);
fprintf('Native maximin separation %.12g with %d ties\n',best,numel(ties));
end
