function result = runGrid()
%RUNGRID Generate an independent grid without reading Python tables.
m = buildInstrument();
widths = [0.25 0.5 0.75 1 0.5 1 0.25 0.75 1 0.5 1 0.5];
patterns = [ones(1,8) zeros(1,4); 1 1 1 0 -1 -1 -1 0 1 1 0 0; ...
            0 0.25 0.5 0.75 1 0.5 0 -0.5 -1 -0.5 0 0];
labels = ["step" "reverse" "stair"];
pairs = [0.5 2;2 0.5;1 1;1 3;3 1];
tables = cell(60,1);
n = 0;
for j = 1:3
    setting = 0;
    for k = 1:5
        for feedback = [0 0.8]
            for compression = [0 2]
                params = [pairs(k,:) feedback compression 0.5];
                trace = sweepInstrument(m,widths,patterns(j,:),params);
                values = [repmat([setting params],12,1) (0:11)' patterns(j,:)' trace];
                block = array2table(values,'VariableNames',{'setting','a','b','feedback',...
                    'compression','persistence','segment','command','time','gauge','pointer','screen'});
                n = n+1;
                tables{n} = [table(repmat(labels(j),12,1),'VariableNames',{'experiment'}) block];
                setting = setting+1;
            end
        end
    end
end
result = vertcat(tables{:});
end
