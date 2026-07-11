.PHONY: run train dashboard clean

run:
	python src/main_project_kaggle.py

dashboard:
	streamlit run app/app_kaggle.py

train:
	python src/main_project_kaggle.py

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete