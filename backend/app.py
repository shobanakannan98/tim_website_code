from flask import Flask, request, render_template, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import create_engine
from datetime import datetime
import pandas as pd 
from openpyxl import Workbook


app = Flask(__name__)
@app.after_request
def allow_iframe(response):
    response.headers['X-Frame-Options'] = 'ALLOWALL'
    # Optionally relax CSP for framing (adjust domain as needed)
    # response.headers['Content-Security-Policy'] = "frame-ancestors 'self' *"
    return response


app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:shobana98@localhost/fleet_management'
db = SQLAlchemy(app)
engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'])

@app.route('/')
def home():
    return render_template('index.html')




# @app.route('/event',methods=['POST'])
# def create_event():
#     description = request.json.get('description')
#     event = Event(description)
#     db.session.add(event)
#     db.session.commit()
#     return format_event(event)

# @app.route('/events', methods=['GET'])
# def get_events():
#     events = Event.query.order_by(Event.id.asc()).all()
#     event_list = []
#     for event in events:
#         event_list.append(format_event(event))
#     return {'events': event_list} 



class MainTransaktionsTable(db.Model):
    __tablename__ = 'main_transaktions_table'

    transaktions_id = db.Column(db.String(50), primary_key=True)
    fahrtdatum = db.Column(db.Date, primary_key=True)
    fahrzeug = db.Column(db.String(100), nullable=False)
    fahrzeug_status = db.Column(db.String(50), nullable=False)
    fahrer_name = db.Column(db.String(100), nullable=False)
    startort = db.Column(db.String(100), nullable=False)
    zielort = db.Column(db.String(100), nullable=False)
    geplante_abfahrtszeit = db.Column(db.Time, nullable=False)
    tatsaechliche_abfahrtszeit = db.Column(db.Time, nullable=True)
    geplante_ankunftszeit = db.Column(db.Time, nullable=False)
    tatsaechliche_ankunftszeit = db.Column(db.Time, nullable=True)
    distanz_km = db.Column(db.Float, nullable=False)
    kraftstoff_liter = db.Column(db.Float, nullable=False)
    sla_zeitfenster = db.Column(db.String(50), nullable=False)
    punktlich = db.Column(db.Boolean, nullable=False)


def __init__(self, **kwargs):
    for field in kwargs:
        setattr(self, field, kwargs[field])

def format_transaktion(row):
    return {
        'transaktions_id': row.transaktions_id,
        'fahrtdatum': row.fahrtdatum.isoformat(),  # Converts date to 'YYYY-MM-DD'
        'fahrzeug': row.fahrzeug,
        'fahrzeug_status': row.fahrzeug_status,
        'fahrer_name': row.fahrer_name,
        'startort': row.startort,
        'zielort': row.zielort,
        'geplante_abfahrtszeit': row.geplante_abfahrtszeit.strftime('%H:%M') if row.geplante_abfahrtszeit else None,
        'tatsaechliche_abfahrtszeit': row.tatsaechliche_abfahrtszeit.strftime('%H:%M') if row.tatsaechliche_abfahrtszeit else None,
        'geplante_ankunftszeit': row.geplante_ankunftszeit.strftime('%H:%M') if row.geplante_ankunftszeit else None,
        'tatsaechliche_ankunftszeit': row.tatsaechliche_ankunftszeit.strftime('%H:%M') if row.tatsaechliche_ankunftszeit else None,
        'distanz_km': row.distanz_km,
        'kraftstoff_liter': row.kraftstoff_liter,
        'sla_zeitfenster': row.sla_zeitfenster,
        'punktlich': row.punktlich
    }



# gets the data from postgress and adds three columns

@app.route('/transaktionen', methods=['GET'])
def transaktionen():
    transaktionen = MainTransaktionsTable.query.all()
    transaktionen_list = [format_transaktion(t) for t in transaktionen]
    return jsonify({"transaktionen": transaktionen_list})

# to post the Edited data from postgress and adds three columns

@app.route('/export-transaktionen', methods=['POST'])
def export_transaktionen():
    from flask import request
    import pandas as pd

    payload = request.get_json()
    rows = payload.get('rows', [])
    df = pd.DataFrame(rows)
    df.to_excel("transactions_edit.xlsx", index=False)
    return {"message": "Exported to Excel successfully"}




    

    
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)