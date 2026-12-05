from flask import Flask, render_template, request
from model.model import predict_cancellation

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        booking_data = {
            "hotel": request.form["hotel"],
            "lead_time": int(request.form["lead_time"]),
            "arrival_date_year": int(request.form["arrival_date_year"]),
            "arrival_date_month": request.form["arrival_date_month"],
            "stays_in_weekend_nights": int(request.form["stays_in_weekend_nights"]),
            "stays_in_week_nights": int(request.form["stays_in_week_nights"]),
            "adults": int(request.form["adults"]),
            "children": int(request.form["children"]),
            "babies": int(request.form["babies"]),
            "meal": request.form["meal"],
            "country": request.form["country"],
            "market_segment": request.form["market_segment"],
            "distribution_channel": request.form["distribution_channel"],
            "is_repeated_guest": int(request.form["is_repeated_guest"]),
            "previous_cancellations": int(request.form["previous_cancellations"]),
            "previous_bookings_not_canceled": int(request.form["previous_bookings_not_canceled"]),
            "reserved_room_type": request.form["reserved_room_type"],
            "deposit_type": request.form["deposit_type"],
            "agent": request.form["agent"],
            "customer_type": request.form["customer_type"],
            "adr": float(request.form["adr"]),
            "required_car_parking_spaces": int(request.form["required_car_parking_spaces"]),
            "total_of_special_requests": int(request.form["total_of_special_requests"])
        }

        result = predict_cancellation(booking_data)

        recommendation = (
            "Consider sending a booking confirmation or reminder."
            if result["prediction"] == 1
            else "The booking has a lower predicted cancellation risk."
        )

        return render_template(
            "result.html",
            probability=result["probability"],
            status=result["status"],
            recommendation=recommendation
        )

    except Exception as e:
        return f"Prediction error: {str(e)}", 400


if __name__ == "__main__":
    app.run(debug=True)
