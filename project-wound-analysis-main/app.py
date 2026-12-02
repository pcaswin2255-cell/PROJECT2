import os
import sys
import traceback
import numpy as np
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from utils.image_processing import preprocess_image, extract_features
from model.prediction import predict_healing_time, suggest_medicines, analyze_wound_severity
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.units import inch
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload size
app.secret_key = 'wound_analysis_secret_key'

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
pytg
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        print("Upload request received", file=sys.stderr)
        
        if 'file' not in request.files:
            print("No file part in request", file=sys.stderr)
            return jsonify({'error': 'No file part'}), 400
        
        file = request.files['file']
        print(f"File received: {file.filename}", file=sys.stderr)
        
        if file.filename == '':
            print("Empty filename", file=sys.stderr)
            return jsonify({'error': 'No selected file'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            print(f"Saving file to: {file_path}", file=sys.stderr)
            file.save(file_path)
            
            # Process the image
            try:
                print("Starting image preprocessing", file=sys.stderr)
                processed_image = preprocess_image(file_path)
                
                print("Extracting features", file=sys.stderr)
                features = extract_features(processed_image)
                
                print("Predicting healing time", file=sys.stderr)
                healing_time, confidence = predict_healing_time(features)
                
                print("Analyzing wound severity", file=sys.stderr)
                wound_severity = analyze_wound_severity(features)
                
                print("Suggesting medicines", file=sys.stderr)
                medicine_recommendations = suggest_medicines(features, healing_time)
                
                result = {
                    'filename': filename,
                    'file_url': f'/static/uploads/{filename}',
                    'healing_time': healing_time,
                    'confidence': confidence,
                    'wound_severity': wound_severity,
                    'features': {
                        'size': features.get('size', 'N/A'),
                        'color': features.get('color', 'N/A'),
                        'texture': features.get('texture', 'N/A')
                    },
                    'medicines': medicine_recommendations
                }
                
                print("Processing successful, returning result", file=sys.stderr)
                return jsonify(result)
            except Exception as e:
                error_msg = str(e)
                print(f"Error processing image: {error_msg}", file=sys.stderr)
                print(traceback.format_exc(), file=sys.stderr)
                return jsonify({'error': error_msg}), 500
        
        print("File type not allowed", file=sys.stderr)
        return jsonify({'error': 'File type not allowed'}), 400
    except Exception as e:
        error_msg = str(e)
        print(f"Unexpected error in upload_file: {error_msg}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return jsonify({'error': f"Server error: {error_msg}"}), 500

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/medicines')
def medicines():
    return render_template('medicines.html')

@app.route('/generate-report', methods=['POST'])
def generate_report():
    """Generate and download a professional PDF report of the wound analysis."""
    try:
        if not PDF_AVAILABLE:
            return jsonify({'error': 'PDF generation not available. Install reportlab.'}), 500
        
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No analysis data provided'}), 400
        
        # Create PDF
        from io import BytesIO
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
        
        pdf_buffer = BytesIO()
        doc = SimpleDocTemplate(pdf_buffer, pagesize=letter, rightMargin=0.75*inch, leftMargin=0.75*inch, topMargin=0.75*inch, bottomMargin=0.75*inch)
        
        # Container for PDF elements
        story = []
        styles = getSampleStyleSheet()
        
        # Define custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=28,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=6,
            alignment=1,  # Center
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#764ba2'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold',
            borderPadding=10,
            backColor=colors.HexColor('#f0f2ff')
        )
        
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['BodyText'],
            fontSize=11,
            spaceAfter=6,
            alignment=4  # Left
        )
        
        # Header/Title
        story.append(Paragraph("🏥 WOUND ANALYSIS REPORT", title_style))
        story.append(Spacer(1, 0.15*inch))
        
        # Report Info
        report_info = f"<b>Report Generated:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}"
        story.append(Paragraph(report_info, body_style))
        story.append(Spacer(1, 0.25*inch))
        
        # Analysis Summary Section
        story.append(Paragraph("ANALYSIS SUMMARY", heading_style))
        
        # Create summary table
        summary_data = [
            ['METRIC', 'RESULT', 'STATUS'],
            ['Wound Severity', data.get('wound_severity', 'N/A').upper(), '⚠️'],
            ['Healing Timeline', data.get('healing_time', 'N/A'), '📅'],
            ['Confidence Level', data.get('confidence', 'N/A'), '✓']
        ]
        
        summary_table = Table(summary_data, colWidths=[1.8*inch, 2*inch, 0.7*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#667eea')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9ff')])
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 0.25*inch))
        
        # Wound Features Section
        features = data.get('features', {})
        if features:
            story.append(Paragraph("WOUND CHARACTERISTICS", heading_style))
            
            features_data = [
                ['CHARACTERISTIC', 'ANALYSIS'],
                ['Size', features.get('size', 'N/A')],
                ['Color Pattern', features.get('color', 'N/A')],
                ['Texture & Condition', features.get('texture', 'N/A')]
            ]
            
            features_table = Table(features_data, colWidths=[2*inch, 2.5*inch])
            features_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#764ba2')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9ff')])
            ]))
            
            story.append(features_table)
            story.append(Spacer(1, 0.25*inch))
        
        # Medicine Recommendations Section
        medicines = data.get('medicines', [])
        if medicines:
            story.append(Paragraph("RECOMMENDED TREATMENT & MEDICATIONS", heading_style))
            
            med_data = [['MEDICATION/TREATMENT', 'DOSAGE/APPLICATION']]
            
            for med in medicines:
                if isinstance(med, dict):
                    med_name = med.get('name', 'Unknown')
                    med_dosage = med.get('dosage', 'As recommended')
                    med_data.append([med_name, med_dosage])
                else:
                    med_data.append([str(med), 'Follow instructions'])
            
            medicines_table = Table(med_data, colWidths=[2.25*inch, 2.25*inch])
            medicines_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#ff9800')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#cccccc')),
                ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 10),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fff9f0')])
            ]))
            
            story.append(medicines_table)
            story.append(Spacer(1, 0.3*inch))
        
        # Important Notes Section
        story.append(Paragraph("IMPORTANT MEDICAL DISCLAIMER", heading_style))
        disclaimer = """
        <b>⚠️ CRITICAL INFORMATION:</b><br/>
        This report is generated by an AI-powered Wound Analysis System and is provided for informational purposes only. 
        <b>This is NOT a substitute for professional medical advice, diagnosis, or treatment.</b><br/><br/>
        
        <b>Please consult with a licensed healthcare professional or physician</b> before starting any treatment or medication. 
        The recommendations in this report should be reviewed and approved by a qualified medical practitioner.
        In case of severe wound infection, signs of sepsis, or any concerning symptoms, seek immediate emergency medical care.
        """
        story.append(Paragraph(disclaimer, body_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Footer
        footer_text = f"""
        <font size="8" color="#999999">
        Wound Analysis System | Confidential Medical Report<br/>
        Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Report Reference: {datetime.now().strftime('%Y%m%d%H%M%S')}<br/>
        For more information, visit your healthcare provider or call your local medical facility.
        </font>
        """
        story.append(Paragraph(footer_text, body_style))
        
        # Build PDF
        doc.build(story)
        
        # Prepare response
        pdf_buffer.seek(0)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'wound_analysis_report_{timestamp}.pdf'
        
        print(f"Professional PDF report generated: {filename}", file=sys.stderr)
        
        try:
            # Try Flask 2.1+ parameter name
            return send_file(
                pdf_buffer,
                mimetype='application/pdf',
                as_attachment=True,
                download_name=filename
            )
        except TypeError:
            # Fall back to older Flask parameter name
            return send_file(
                pdf_buffer,
                mimetype='application/pdf',
                as_attachment=True,
                attachment_filename=filename
            )
    
    except Exception as e:
        error_msg = str(e)
        print(f"Error generating report: {error_msg}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return jsonify({'error': f"Report generation failed: {error_msg}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9876, debug=True)