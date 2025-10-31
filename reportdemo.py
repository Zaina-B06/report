import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import json
import tempfile
from typing import Dict, List, Any

# Set matplotlib style
plt.style.use('default')

def create_report_page():
    st.set_page_config(
        page_title="PCOSight AI - Your Wellness Report",
        page_icon="📊",
        layout="wide"
    )
    
    # Custom CSS for report styling with your theme
    st.markdown("""
    <style>
    .report-header {
        background: linear-gradient(135deg, #8A2BE2 0%, #9370DB 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #8A2BE2;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 0.5rem 0;
    }
    .insight-box {
        background: #F8F6FF;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    .section-header {
        color: #8A2BE2;
        border-bottom: 2px solid #F8F6FF;
        padding-bottom: 0.5rem;
        margin-bottom: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class='report-header'>
        <h1>📊 Your PCOS Wellness Report</h1>
        <p>Comprehensive insights from your emotional, fitness, and health journey</p>
    </div>
    """, unsafe_allow_html=True)

    # Generate dummy data
    report_data = generate_dummy_data()
    
    # Report Controls
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        report_period = st.selectbox(
            "Report Period",
            ["Last 7 days", "Last 30 days", "Last 90 days", "All time"],
            index=1
        )
    
    with col2:
        report_type = st.selectbox(
            "Report Type",
            ["Comprehensive", "Emotional Focus", "Fitness Focus", "Health Metrics"]
        )
    
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄 Refresh Report", use_container_width=True):
            st.rerun()

    # Main Report Content
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Overview", "💖 Emotional Health", "💪 Fitness", "📋 Recommendations"])
    
    with tab1:
        display_overview_tab(report_data, report_period)
    
    with tab2:
        display_emotional_health_tab(report_data, report_period)
    
    with tab3:
        display_fitness_tab(report_data, report_period)
    
    with tab4:
        display_recommendations_tab(report_data, report_period)
    
    # PDF Export Section
    st.markdown("---")
    st.markdown("### 📤 Export Your Report")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📄 Generate Report", use_container_width=True):
            try:
                file_path = generate_pdf_report(report_data, report_period)
                
                # Determine file type and MIME type
                if file_path.endswith('.pdf'):
                    file_label = "⬇️ Download PDF Report"
                    mime_type = "application/pdf"
                    file_name = f"pcos_wellness_report_{datetime.now().strftime('%Y%m%d')}.pdf"
                else:
                    file_label = "⬇️ Download HTML Report"
                    mime_type = "text/html"
                    file_name = f"pcos_wellness_report_{datetime.now().strftime('%Y%m%d')}.html"
                
                with open(file_path, "rb") as f:
                    file_bytes = f.read()
                
                st.download_button(
                    label=file_label,
                    data=file_bytes,
                    file_name=file_name,
                    mime=mime_type,
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"Report generation failed: {str(e)}")

    with col2:
        # Export raw data
        if st.button("📊 Export Raw Data (CSV)", use_container_width=True):
            csv_data = export_to_csv(report_data)
            st.download_button(
                label="⬇️ Download CSV Data",
                data=csv_data,
                file_name=f"pcos_raw_data_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                use_container_width=True
            )

def generate_dummy_data() -> Dict[str, Any]:
    """Generate comprehensive dummy data for demonstration"""
    
    # Emotional data
    emotions = ['😌 Calm', '😤 Irritable', '😴 Exhausted', '💪 Motivated', '😞 Overwhelmed', '🌸 Hopeful']
    emotional_data = []
    
    for i in range(30):
        date = datetime.now() - timedelta(days=29-i)
        emotional_data.append({
            'timestamp': date,
            'emotion': np.random.choice(emotions, p=[0.2, 0.15, 0.15, 0.2, 0.1, 0.2]),
            'sleep_quality': np.random.randint(4, 10),
            'stress_level': np.random.randint(3, 9),
            'water_intake': np.random.choice(['Low', 'Moderate', 'High'], p=[0.2, 0.5, 0.3]),
            'menstrual_phase': np.random.choice(['Follicular', 'Ovulatory', 'Luteal', 'Menstrual']),
            'notes': f"Sample note for {date.strftime('%Y-%m-%d')}"
        })
    
    # Fitness data
    workout_types = ['Yoga', 'Walking', 'Strength Training', 'Pilates', 'Rest Day']
    fitness_data = []
    
    for i in range(30):
        date = datetime.now() - timedelta(days=29-i)
        fitness_data.append({
            'date': date,
            'workout_type': workout_types[i % len(workout_types)],
            'duration_minutes': np.random.choice([30, 45, 60, 0], p=[0.3, 0.3, 0.2, 0.2]),
            'intensity': np.random.choice(['Low', 'Moderate', 'High'], p=[0.4, 0.4, 0.2]),
            'status': np.random.choice(['Completed', 'Partial', 'Skipped'], p=[0.7, 0.2, 0.1]),
            'energy_level': np.random.randint(5, 10)
        })
    
    # User profile
    user_profile = {
        'name': 'Alex Johnson',
        'age': 28,
        'pcos_type': 'Insulin Resistant',
        'fitness_level': 'Intermediate',
        'primary_goal': 'Hormonal Balance'
    }
    
    # Health metrics
    health_metrics = {
        'avg_sleep_quality': 7.2,
        'avg_stress_level': 5.8,
        'mood_consistency': 75,
        'workout_consistency': 68,
        'hydration_score': 82
    }
    
    return {
        'emotional_data': emotional_data,
        'fitness_data': fitness_data,
        'user_profile': user_profile,
        'health_metrics': health_metrics,
        'journal_entries': [],
        'goals': []
    }

def display_overview_tab(report_data: Dict, period: str):
    """Display overview tab with key metrics"""
    
    st.markdown("### 📊 Key Metrics Overview")
    
    # Create metrics cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Mood Consistency", 
            f"{report_data['health_metrics']['mood_consistency']}%", 
            "+5% from last month"
        )
    
    with col2:
        st.metric(
            "Workout Consistency", 
            f"{report_data['health_metrics']['workout_consistency']}%", 
            "+8% from last month"
        )
    
    with col3:
        st.metric(
            "Avg Sleep Quality", 
            f"{report_data['health_metrics']['avg_sleep_quality']}/10", 
            "Good"
        )
    
    with col4:
        st.metric(
            "Hydration Score", 
            f"{report_data['health_metrics']['hydration_score']}%", 
            "Excellent"
        )
    
    # Mood and Activity Trends
    st.markdown("### 📈 Mood & Activity Trends")
    
    if report_data['emotional_data']:
        emotional_df = pd.DataFrame(report_data['emotional_data'])
        emotional_df['date'] = pd.to_datetime(emotional_df['timestamp'])
        
        # Create two charts side by side
        col1, col2 = st.columns(2)
        
        with col1:
            # Stress level trend
            fig1, ax1 = plt.subplots(figsize=(8, 4))
            ax1.plot(emotional_df['date'], emotional_df['stress_level'], 
                    marker='o', linewidth=2, markersize=3, color='#8A2BE2')
            ax1.set_title('Stress Level Trend', fontweight='bold')
            ax1.set_xlabel('Date')
            ax1.set_ylabel('Stress Level')
            ax1.grid(True, alpha=0.3)
            ax1.xaxis.set_major_formatter(mdates.DateFormatter('%m/%d'))
            plt.xticks(rotation=45)
            plt.tight_layout()
            st.pyplot(fig1)
        
        with col2:
            # Sleep quality trend
            fig2, ax2 = plt.subplots(figsize=(8, 4))
            ax2.plot(emotional_df['date'], emotional_df['sleep_quality'], 
                    marker='s', linewidth=2, markersize=3, color='#9370DB')
            ax2.set_title('Sleep Quality Trend', fontweight='bold')
            ax2.set_xlabel('Date')
            ax2.set_ylabel('Sleep Quality')
            ax2.grid(True, alpha=0.3)
            ax2.xaxis.set_major_formatter(mdates.DateFormatter('%m/%d'))
            plt.xticks(rotation=45)
            plt.tight_layout()
            st.pyplot(fig2)

def display_emotional_health_tab(report_data: Dict, period: str):
    """Display emotional health insights"""
    
    emotional_df = pd.DataFrame(report_data['emotional_data'])
    
    st.markdown("### 💖 Emotional Health Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Emotion distribution
        st.markdown("#### Emotion Distribution")
        emotion_counts = emotional_df['emotion'].value_counts()
        
        fig1, ax1 = plt.subplots(figsize=(8, 6))
        colors = ['#8A2BE2', '#9370DB', '#D8BFD8', '#E6E6FA', '#F8F6FF', '#FFB6C1']
        
        wedges, texts, autotexts = ax1.pie(
            emotion_counts.values, 
            labels=emotion_counts.index,
            autopct='%1.1f%%',
            colors=colors[:len(emotion_counts)],
            startangle=90
        )
        
        ax1.set_title('Your Emotional Patterns', fontweight='bold')
        plt.tight_layout()
        st.pyplot(fig1)
    
    with col2:
        # Sleep vs Stress correlation
        st.markdown("#### Sleep vs Stress Correlation")
        fig2, ax2 = plt.subplots(figsize=(8, 6))
        
        scatter = ax2.scatter(
            emotional_df['sleep_quality'], 
            emotional_df['stress_level'],
            c=emotional_df['stress_level'],
            cmap='RdYlBu_r',
            alpha=0.7,
            s=60
        )
        
        ax2.set_xlabel('Sleep Quality (1-10)')
        ax2.set_ylabel('Stress Level (1-10)')
        ax2.set_title('Sleep Quality vs Stress Level', fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        plt.colorbar(scatter, ax=ax2, label='Stress Level')
        plt.tight_layout()
        st.pyplot(fig2)
    
    # Key insights
    st.markdown("### 💡 Emotional Insights")
    
    insights = [
        "You're most calm on days following good sleep (7+ hours)",
        "Stress levels tend to decrease after consistent exercise",
        "Hydration appears to correlate with more positive moods",
        "Your emotional tracking consistency has improved this month!"
    ]
    
    for insight in insights:
        st.markdown(f"<div class='insight-box'>🌟 {insight}</div>", unsafe_allow_html=True)

def display_fitness_tab(report_data: Dict, period: str):
    """Display fitness progress and insights"""
    
    fitness_df = pd.DataFrame(report_data['fitness_data'])
    
    st.markdown("### 💪 Fitness Progress")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Workout completion
        st.markdown("#### Workout Completion")
        completion_stats = fitness_df['status'].value_counts()
        
        fig1, ax1 = plt.subplots(figsize=(8, 6))
        colors = ['#4CAF50', '#FFC107', '#F44336']
        bars = ax1.bar(completion_stats.index, completion_stats.values, color=colors)
        
        ax1.set_title('Workout Completion Status', fontweight='bold')
        ax1.set_ylabel('Number of Workouts')
        ax1.grid(True, alpha=0.3, axis='y')
        
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom')
        
        plt.tight_layout()
        st.pyplot(fig1)
    
    with col2:
        # Activity types
        st.markdown("#### Activity Distribution")
        activity_types = fitness_df[fitness_df['workout_type'] != 'Rest Day']['workout_type'].value_counts()
        
        fig2, ax2 = plt.subplots(figsize=(8, 6))
        colors = ['#8A2BE2', '#9370DB', '#D8BFD8', '#E6E6FA']
        bars = ax2.bar(activity_types.index, activity_types.values, color=colors[:len(activity_types)])
        
        ax2.set_title('Activity Types', fontweight='bold')
        ax2.set_ylabel('Count')
        ax2.grid(True, alpha=0.3, axis='y')
        
        plt.xticks(rotation=45)
        plt.tight_layout()
        st.pyplot(fig2)
    
    # Fitness insights
    st.markdown("### 🏃‍♀️ Fitness Insights")
    
    fitness_insights = [
        "You've maintained a 68% workout consistency rate this month",
        "Yoga appears to be your most consistent activity",
        "Workout duration averages 45 minutes per session",
        "Rest days are well-distributed throughout the week"
    ]
    
    for insight in fitness_insights:
        st.markdown(f"<div class='metric-card'>{insight}</div>", unsafe_allow_html=True)

def display_recommendations_tab(report_data: Dict, period: str):
    """Display personalized recommendations"""
    
    st.markdown("### 🌟 Personalized Recommendations")
    
    recommendations = [
        "**Sleep Optimization**: Aim for consistent 7-8 hour sleep schedule. Your current average is good, but consistency could improve hormonal balance.",
        "**Stress Management**: Incorporate 10-minute meditation sessions on high-stress days. Your data shows stress peaks mid-week.",
        "**Exercise Variety**: Consider adding swimming once weekly for joint-friendly cardio that's great for PCOS.",
        "**Hydration Focus**: You're doing well with hydration! Maintain 2-3 liters daily to support metabolism.",
        "**Nutrition Timing**: Try having protein-rich snacks 30 minutes before workouts for sustained energy.",
        "**Rest Day Activity**: On rest days, consider gentle walking or stretching to maintain momentum."
    ]
    
    for i, rec in enumerate(recommendations, 1):
        st.markdown(f"""
        <div class='metric-card'>
            <h4>🎯 Recommendation #{i}</h4>
            <p>{rec}</p>
        </div>
        """, unsafe_allow_html=True)

def generate_pdf_report(report_data: Dict, period: str) -> str:
    """Generate PDF report with fallback options"""
    import tempfile
    
    # Calculate metrics
    emotional_count = len(report_data['emotional_data'])
    fitness_count = len(report_data['fitness_data'])
    
    # Create HTML content
    html_content = f"""
    <html>
    <head>
        <style>
            body {{ 
                font-family: Arial, sans-serif; 
                margin: 40px;
                line-height: 1.6;
                color: #262730;
            }}
            .header {{ 
                text-align: center; 
                color: #8A2BE2;
                border-bottom: 2px solid #8A2BE2;
                padding-bottom: 20px;
                margin-bottom: 30px;
            }}
            .section {{ 
                margin: 30px 0; 
                padding: 20px;
                background: #F8F6FF;
                border-radius: 10px;
            }}
            .metric {{ 
                background: white; 
                padding: 15px; 
                margin: 10px 0; 
                border-radius: 5px;
                border-left: 4px solid #8A2BE2;
            }}
            .footer {{ 
                text-align: center; 
                margin-top: 40px; 
                color: #666;
                font-size: 12px;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🌸 PCOS Wellness Report</h1>
            <p><strong>Report Period:</strong> {period}</p>
            <p><strong>Generated:</strong> {datetime.now().strftime("%Y-%m-%d at %H:%M")}</p>
        </div>
        
        <div class="section">
            <h2>📊 Key Metrics</h2>
            <div class="metric">
                <strong>Emotional Check-ins:</strong> {emotional_count}
            </div>
            <div class="metric">
                <strong>Fitness Activities:</strong> {fitness_count}
            </div>
            <div class="metric">
                <strong>Average Sleep Quality:</strong> {report_data['health_metrics']['avg_sleep_quality']}/10
            </div>
            <div class="metric">
                <strong>Workout Consistency:</strong> {report_data['health_metrics']['workout_consistency']}%
            </div>
        </div>
        
        <div class="section">
            <h2>🎯 Top Recommendations</h2>
            <div class="metric">• Maintain consistent sleep schedule of 7-8 hours</div>
            <div class="metric">• Incorporate stress-reduction techniques</div>
            <div class="metric">• Add variety to your exercise routine</div>
            <div class="metric">• Continue excellent hydration habits</div>
        </div>
        
        <div class="footer">
            <p>Generated by PCOSight AI</p>
        </div>
    </body>
    </html>
    """
    
    # Try weasyprint first, fallback to HTML if it fails
    try:
        from weasyprint import HTML
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
        HTML(string=html_content).write_pdf(temp_file.name)
        return temp_file.name
    except Exception as e:
        # Fallback: Save as HTML with instructions
        st.warning("⚠️ PDF generation failed. Downloading as HTML file instead.")
        st.info("You can convert this HTML to PDF by opening it in a browser and using 'Print → Save as PDF'")
        
        # Add conversion instructions to the HTML
        html_with_instructions = html_content.replace(
            '</body>',
            '''
            <div style="background: #fff3cd; padding: 15px; border-radius: 5px; margin-top: 20px;">
                <h3>📄 How to convert to PDF:</h3>
                <ol>
                    <li>Open this file in your web browser</li>
                    <li>Press <strong>Ctrl+P</strong> (Windows) or <strong>Cmd+P</strong> (Mac)</li>
                    <li>Choose "Save as PDF" as your printer</li>
                    <li>Click "Save" to download as PDF</li>
                </ol>
            </div>
            </body>
            '''
        )
        
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.html')
        with open(temp_file.name, 'w', encoding='utf-8') as f:
            f.write(html_with_instructions)
        return temp_file.name

def export_to_csv(report_data: Dict) -> str:
    """Export data to CSV format"""
    all_data = []
    
    # Add emotional data
    for entry in report_data['emotional_data']:
        all_data.append({
            'type': 'emotional',
            'date': entry.get('timestamp'),
            'emotion': entry.get('emotion'),
            'sleep_quality': entry.get('sleep_quality'),
            'stress_level': entry.get('stress_level'),
            'water_intake': entry.get('water_intake'),
            'menstrual_phase': entry.get('menstrual_phase')
        })
    
    # Add fitness data
    for entry in report_data['fitness_data']:
        all_data.append({
            'type': 'fitness',
            'date': entry.get('date'),
            'workout_type': entry.get('workout_type'),
            'duration_minutes': entry.get('duration_minutes'),
            'intensity': entry.get('intensity'),
            'status': entry.get('status')
        })
    
    df = pd.DataFrame(all_data)
    return df.to_csv(index=False)

# Run the report page
if __name__ == "__main__":
    create_report_page()