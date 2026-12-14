from unittest.mock import patch

from rest_framework.test import APITestCase

from .models import ClimatePrediction


class ClimateActionApiTests(APITestCase):
    @patch("climate.views.predict_risk", return_value="High")
    def test_predict_risk_returns_result_and_saves_prediction(self, predict_risk):
        response = self.client.post(
            "/api/predict-risk/",
            {
                "temperature": 28,
                "humidity": 70,
                "rainfall": 12,
                "wind_speed": 8,
                "water_level": 3,
            },
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["risk"], "High")
        self.assertEqual(ClimatePrediction.objects.count(), 1)
        predict_risk.assert_called_once()

    def test_impact_calculator_returns_score_and_rating(self):
        response = self.client.post(
            "/api/impact-calculator/",
            {
                "electricity": 100,
                "water": 200,
                "transport": "car",
            },
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, {
            "carbon_score": 84.0,
            "rating": "Good",
        })
