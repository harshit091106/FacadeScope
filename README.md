# FacadeScope

### A Data-Driven Exploratory Analysis of Architectural Facades and Building Characteristics

FacadeScope is an interactive Streamlit dashboard for exploring building facade characteristics and building-level attributes across countries. It presents an overview of the dataset, country-level exploration, facade analysis, and a building-details view.


## Live Dashboard

Explore the deployed FacadeScope dashboard here:

[**Launch FacadeScope Dashboard**](https://facadescope.streamlit.app/)

The dashboard is deployed using Streamlit Community Cloud.


## Dashboard features

- **Overview:** dataset KPIs, a dataset preview, country and floor distributions, facade-feature summaries, and a facade-width-versus-height scatter plot.
- **Country Exploration:** multi-country filtering, country record comparisons, a building-characteristics correlation heatmap, and average height by floor count.
- **Facade Analysis:** building height versus floor count, height distributions across countries, and facade-feature composition and comparison.
- **Building Details:** a filter-aware table of selected building attributes.

## Technology stack

- Python
- Streamlit
- Pandas
- Plotly Express

## Project structure

```text
FacadeScope/
├── app.py
├── facadescope_dashboard_data.csv
├── requirements.txt
├── README.md
├── .gitignore
└── assets/
    └── screenshots/
```

## Run locally

1. Install Python 3.10 or newer.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Create and activate a virtual environment (recommended).
5. Install dependencies and launch the app:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

The dashboard expects `facadescope_dashboard_data.csv` in the same directory as `app.py`.

## Deploy with Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account and create a new app.
4. Select this repository, its deployment branch (usually `main`), and `app.py` as the main file.
5. Deploy the app.

## Dataset, licence, and attribution

The dashboard uses a prepared CSV dataset named `facadescope_dashboard_data.csv`, based on the LSAA `Properties23K.csv` subset. The upstream LSAA repository states that its dataset materials, including CSV metadata, are released under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** licence. This permits redistribution and adaptation for non-commercial purposes when the required attribution is provided, changes are indicated, and derivative material is shared under the same licence.

**Dataset attribution:** Peihao Zhu, Wamiq Reyaz Para, Anna Frühstück, John Femiani, and Peter Wonka, “Large-Scale Architectural Asset Extraction from Panoramic Imagery,” *IEEE Transactions on Visualization and Computer Graphics*, 28(2), 1301–1316 (2022). DOI: [10.1109/TVCG.2020.3010694](https://doi.org/10.1109/TVCG.2020.3010694).

- Original dataset and licence information: [LSAA dataset repository](https://github.com/ZPdesu/lsaa-dataset).
- Dataset licence: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Changes: this project uses a prepared/dashboard-ready CSV derived from the LSAA `Properties23K.csv` subset. The project-specific preparation and any additional derived fields should be described as changes when redistributing the data.

The dataset's non-commercial condition matters: keep use and hosting non-commercial unless you obtain separate permission from the relevant rights holders. The dataset licence applies to the dataset and its adaptations; it does not automatically license the FacadeScope application code. See [`DATASET_LICENSE.md`](DATASET_LICENSE.md) for the dataset notice. This is a practical attribution note, not legal advice.

## Screenshots
<img width="1917" height="965" alt="Screenshot 2026-12-16 204334" src="https://github.com/user-attachments/assets/f54da188-e320-4e52-a795-5f565df1c12c" />
<img width="1853" height="908" alt="Screenshot 2026-12-16 204509" src="https://github.com/user-attachments/assets/51e931dd-12bf-4a96-bb3e-a072902c00e9" />
<img width="1917" height="970" alt="Screenshot 2026-12-16 204542" src="https://github.com/user-attachments/assets/804f6cb9-8b74-45b7-8302-670632bdfc86" />
<img width="1917" height="890" alt="Screenshot 2026-12-16 204600" src="https://github.com/user-attachments/assets/8f91c396-f6a8-46be-b6af-8bcb7d48b77c" />


## Project status

The interactive dashboard implementation is prepared. Public release and live deployment are pending repository setup, dataset-licence verification, and deployment testing.


## Dataset Attribution & Licensing

This project uses the **Large Scale Architectural Asset Dataset (LSAA)**, specifically the `Properties23K.csv` dataset.

**Original dataset:** [LSAA – Large Scale Architectural Asset Dataset](https://github.com/ZPdesu/lsaa-dataset)

**Original research paper:**  
*Large Scale Architectural Asset Extraction from Panoramic Imagery*  
Authors: Peihao Zhu, Wamiq Reyaz Para, Anna Fruehstueck, John Femiani, and Peter Wonka.

**Dataset licence:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).

The dataset used in FacadeScope has been processed and prepared for exploratory data analysis. The original dataset creators retain their original attribution.

Any redistribution or adaptation of the dataset must comply with the original licence terms.
