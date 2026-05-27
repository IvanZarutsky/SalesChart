# Sales Chart

Простой скрипт на Python для построения графика продаж из CSV-файла.

## Установка

\`\`\`bash
git clone https://github.com/USERNAME/sales-chart.git
cd sales-chart
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
\`\`\`

## Использование

\`\`\`bash
# Линейный график
python main.py

# Столбчатая диаграмма
python main.py --kind bar

# Сохранить в файл
python main.py --kind bar --output chart.png

# Другой CSV
python main.py --data data/sales_2024.csv
\`\`\`

## Формат данных

CSV с двумя колонками: \`month\` и \`sales\`.

## Лицензия

MIT