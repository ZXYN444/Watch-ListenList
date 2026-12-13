# Python_Advanced_Project
<h1>        Watch & Listen List
</h1>
---

A clear Python console application that lets you track, rate, and search movies, series, games, and music. The data is automatically saved in a JSON file.

## Functions

- **Add Items:** Adding items to ur list
- **Watch List:** See ur whole list
- **Search:** Search an Item in ur list
- **Delete:** Delete an item from ur list
- **Optimize:** List is optimized from high to low or low to high
- **Average Rating:** Ur list average rating
- **Automatic saving:** Ur list is getting saved automatically to JSON in `data/lijst.json`

## Dependencies

- Python 3.10+ ( no need for `pip install` only if u want to test it :3)

## Use

In terminal do..ss

```bash
python src/main.py
```

## Map Structure

```text
kijk-luisterlijst/
├── data/
│   └── lijst.json          
├── src/
│   ├── __init__.py
│   ├── logica.py           
│   ├── main.py             
│   └── ui.py              
├── test/
│   ├── __init__.py
│   └── test_logica.py      
└── README.md