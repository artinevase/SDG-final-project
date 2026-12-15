from __future__ import annotations

import os
import sqlite3
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

APP_DIR = Path(__file__).parent
DB_PATH = Path(os.getenv('LEARNMATE_DB_PATH', APP_DIR / 'data' / 'learnmate.db'))
DB_PATH.parent.mkdir(parents=True, exist_ok=True)
st.set_page_config(page_title='LearnMate AI', page_icon='🎓', layout='wide')

SUBJECTS = {
    'Mathematics': {'Linear Equations': [('Solve 2x + 5 = 13.', ['x = 4','x = 5','x = 6','x = 9'], 0, 'Subtract 5: 2x = 8. Divide by 2: x = 4.'), ('If 3x = 21, what is x?', ['6','7','8','9'], 1, 'Divide both sides by 3: x = 7.')], 'Geometry Basics': [('The sum of angles in a triangle is:', ['90°','180°','270°','360°'], 1, 'Triangle angles add up to 180°.')], 'Probability Basics': [('A fair coin is tossed once. P(heads) is:', ['0','1/4','1/2','1'], 2, 'One favourable outcome out of two: 1/2.')]},
    'Physics': {"Newton's Laws of Motion": [('Which law is also called the law of inertia?', ['First law','Second law','Third law','Law of gravitation'], 0, "Newton's first law describes inertia.")], "Electricity & Ohm's Law": [('Ohm\'s law is:', ['V = IR','P = VI','F = ma','E = mc²'], 0, 'Voltage equals current multiplied by resistance: V = IR.')], 'Light & Optics': [('A plane mirror forms an image that is:', ['Real and inverted','Virtual and erect','Real and erect','Virtual and inverted'], 1, 'A plane mirror forms a virtual, erect image.')]},
    'Computer Science': {'Python Fundamentals': [('Which keyword defines a function in Python?', ['func','define','def','function'], 2, 'Python uses def to define a function.')], 'Data Structures': [('Which structure follows FIFO?', ['Stack','Queue','Tree','Graph'], 1, 'A queue follows First In, First Out.')], 'Algorithms': [('Binary search requires input to be:', ['Random','Sorted','Reversed','Unique only'], 1, 'Binary search works on sorted data.')]},
    'Science': {'Photosynthesis': [('Which gas is absorbed during photosynthesis?', ['Oxygen','Nitrogen','Carbon dioxide','Hydrogen'], 2, 'Plants use carbon dioxide and water with light to make glucose and oxygen.')], 'Human Body': [('Which organ pumps blood?', ['Lungs','Heart','Liver','Kidney'], 1, 'The heart pumps blood through the circulatory system.')], 'Ecosystems': [('Organisms that make their own food are called:', ['Consumers','Decomposers','Producers','Predators'], 2, 'Producers make organic food using light or chemical energy.')]},
    'English': {'Grammar Essentials': [('Choose the correct sentence:', ['She go to school.','She goes to school.','She going school.','She gone to school.'], 1, 'Use goes with she in the simple present.')], 'Vocabulary': [('A synonym of rapid is:', ['Slow','Quick','Weak','Quiet'], 1, 'Rapid means fast or quick.')], 'Reading Skills': [('The main idea of a passage is its:', ['Central message','Longest word','First sentence only','Page number'], 0, 'The main idea is the central message.')]},
    'Chemistry': {'Atoms & Molecules': [('The smallest unit of an element that retains its properties is:', ['Cell','Atom','Compound','Mixture'], 1, 'An atom is the smallest unit retaining an element’s chemical identity.')], 'Chemical Reactions': [('A reaction that releases heat is:', ['Endothermic','Exothermic','Neutral','Reversible only'], 1, 'Exothermic reactions release energy as heat.')], 'Acids & Bases': [('A solution with pH 3 is:', ['Acidic','Neutral','Basic','Pure water'], 0, 'A pH below 7 is acidic.')]}
}
NOTES = {
    ('Mathematics','Linear Equations'): 'A linear equation has variables to the first power. Apply the same operation to both sides until the variable is isolated. Example: 2x + 5 = 13 → x = 4.',
    ('Mathematics','Geometry Basics'): 'Geometry studies shapes, sizes and angles. Key fact: the interior angles of a triangle add up to 180°.',
    ('Mathematics','Probability Basics'): 'For equally likely outcomes, probability = favourable outcomes / total outcomes. Values range from 0 to 1.',
    ('Physics',"Newton's Laws of Motion"): "Newton's first law describes inertia; the second law is F = ma; the third law states that action and reaction are equal and opposite.",
    ('Physics',"Electricity & Ohm's Law"): 'Ohm’s law: V = IR, where V is voltage, I is current and R is resistance.',
    ('Physics','Light & Optics'): 'The angle of incidence equals the angle of reflection. A plane mirror forms a virtual, erect image.',
    ('Computer Science','Python Fundamentals'): 'Python is an interpreted high-level language. Core building blocks include variables, types, conditions, loops and functions. Define functions with def.',
    ('Computer Science','Data Structures'): 'A stack follows LIFO; a queue follows FIFO. Trees represent hierarchies and graphs represent relationships.',
    ('Computer Science','Algorithms'): 'An algorithm is a finite sequence of steps. Evaluate correctness, time complexity and space complexity.',
    ('Science','Photosynthesis'): 'Photosynthesis converts light energy into chemical energy. Plants use carbon dioxide and water to produce glucose and oxygen.',
    ('Science','Human Body'): 'The heart pumps blood through the circulatory system, delivering oxygen and nutrients to tissues.',
    ('Science','Ecosystems'): 'An ecosystem includes living organisms and their environment. Producers, consumers and decomposers contribute to energy flow and nutrient cycles.',
    ('English','Grammar Essentials'): 'Grammar describes how words combine into meaningful sentences. Check subject–verb agreement, tense, articles and punctuation.',
    ('English','Vocabulary'): 'Build vocabulary by learning meaning, pronunciation and context, then use each new word in an original sentence.',
    ('English','Reading Skills'): 'Identify the main idea, supporting details, tone and purpose. Look for evidence in the passage.',
    ('Chemistry','Atoms & Molecules'): 'Atoms contain protons, neutrons and electrons. Molecules form when atoms bond; compounds contain elements chemically combined.',
    ('Chemistry','Chemical Reactions'): 'Chemical reactions rearrange atoms to form new substances. Balance equations to conserve each type of atom.',
    ('Chemistry','Acids & Bases'): 'On the pH scale, below 7 is acidic, 7 neutral and above 7 basic.'
}

def db():
    c=sqlite3.connect(DB_PATH, check_same_thread=False)
    c.execute('CREATE TABLE IF NOT EXISTS learners(id INTEGER PRIMARY KEY, name TEXT, level TEXT, subjects TEXT, goal TEXT, created_at TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS attempts(id INTEGER PRIMARY KEY, learner_id INTEGER, subject TEXT, topic TEXT, score INTEGER, total INTEGER, attempted_at TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS chats(id INTEGER PRIMARY KEY, learner_id INTEGER, prompt TEXT, response TEXT, created_at TEXT)')
    c.commit(); return c
conn=db()

st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}.stApp{background:linear-gradient(135deg,#f7f8ff,#f2f1ff 60%,#f5fbff)}
[data-testid="stSidebar"]{background:#10172e}[data-testid="stSidebar"] *{color:#eef1ff!important}
.hero{padding:2rem 2.3rem;border-radius:24px;background:linear-gradient(115deg,#111b38,#34226e 62%,#6734b8);color:white;margin-bottom:1.2rem}
.hero h1{font-size:2.45rem;color:white;margin:.45rem 0}.hero p{color:#dce1f7;font-size:1rem}.eyebrow{color:#91f0d1;font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:.75rem}
.metric,.panel{background:white;border:1px solid #e6e8f2;border-radius:17px;padding:1rem 1.2rem;margin-bottom:.8rem}.metric small{color:#7b8195;font-weight:700}.metric h2{color:#202844;margin:.3rem 0;font-size:1.8rem}div.stButton>button{border-radius:11px;font-weight:700}
</style>''',unsafe_allow_html=True)
st.title('🎓 LearnMate AI')
st.caption('Your personal AI study partner · SDG 4: Quality Education')
if 'learner' not in st.session_state:
    st.markdown('<div class="hero"><div class="eyebrow">Personalised learning · SDG 4</div><h1>Learn smarter, one step at a time.</h1><p>Create a learner profile to organise study notes, guided tutoring, quizzes and progress insights.</p></div>',unsafe_allow_html=True)
    with st.form('profile'):
        name=st.text_input('What should we call you?')
        level=st.selectbox('Education level',['School','College','University','Self-learning'])
        subjects=st.multiselect('Focus subjects',list(SUBJECTS),default=['Mathematics','Physics'])
        goal=st.text_input('Learning goal (optional)')
        ok=st.form_submit_button('Create profile & start learning',type='primary',use_container_width=True)
    if ok:
        if not name.strip() or not subjects: st.error('Enter a name and select at least one subject.')
        else:
            cur=conn.execute('INSERT INTO learners(name,level,subjects,goal,created_at) VALUES(?,?,?,?,?)',(name.strip(),level,','.join(subjects),goal,datetime.now().isoformat()));conn.commit()
            st.session_state.learner={'id':cur.lastrowid,'name':name.strip(),'level':level,'subjects':subjects,'goal':goal};st.rerun()
    st.info('Prototype profile: not an authenticated account. Do not enter sensitive personal information.')
else:
    u=st.session_state.learner
    with st.sidebar:
        st.markdown('## 🎓 LearnMate AI');st.write(f"**{u['name']}** · {u['level']}")
        page=st.radio('LEARNING SPACE',['Home','AI Tutor','Subjects & Notes','Practice Quiz','My Progress'])
        api_key=st.secrets.get('OPENAI_API_KEY',os.getenv('OPENAI_API_KEY',''))
        st.caption('🟢 Live AI enabled' if api_key else '🟡 Guided tutor mode')
        if st.button('Switch profile'):
            del st.session_state.learner;st.rerun()
    if page=='Home':
        records=conn.execute('SELECT score,total FROM attempts WHERE learner_id=?',(u['id'],)).fetchall()
        avg=round(sum(a/b*100 for a,b in records)/len(records)) if records else 0
        st.markdown(f"<div class='hero'><div class='eyebrow'>Welcome back, {u['name']}</div><h1>What will you master today?</h1><p>Ask a question, review a note or take a short quiz. Use your results to choose the next learning step.</p></div>",unsafe_allow_html=True)
        a,b,c,d=st.columns(4)
        for col,label,val in [(a,'RECENT AVERAGE',f'{avg}%'),(b,'QUIZZES TAKEN',len(records)),(c,'FOCUS SUBJECTS',len(u['subjects'])),(d,'STUDY TOPICS',sum(len(SUBJECTS[s]) for s in u['subjects']))]:col.markdown(f"<div class='metric'><small>{label}</small><h2>{val}</h2></div>",unsafe_allow_html=True)
        st.subheader('Your recommended learning path')
        for s in u['subjects']:
            t=next(iter(SUBJECTS[s]));st.markdown(f"<div class='panel'><b>📘 {s} · {t}</b><br><span style='color:#778'>Review the notes, then complete a short quiz.</span></div>",unsafe_allow_html=True)
        if u['goal']:st.info('Learning goal: '+u['goal'])
    elif page=='AI Tutor':
        st.header('💬 LearnMate Tutor');s=st.selectbox('Subject',u['subjects']);t=st.selectbox('Topic', ['Auto-detect']+list(SUBJECTS[s]));prompt=st.text_area('Ask a question',placeholder='Explain a concept simply, give a worked example, or help me revise.')
        if st.button('Ask LearnMate',type='primary'):
            reply=''
            key=st.secrets.get('OPENAI_API_KEY',os.getenv('OPENAI_API_KEY',''))
            if key:
                try:
                    import requests
                    base=st.secrets.get('OPENAI_BASE_URL',os.getenv('OPENAI_BASE_URL','https://api.openai.com/v1'));model=st.secrets.get('OPENAI_MODEL',os.getenv('OPENAI_MODEL','gpt-4o-mini'))
                    res=requests.post(base.rstrip('/')+'/chat/completions',headers={'Authorization':'Bearer '+key},json={'model':model,'messages':[{'role':'system','content':f'You are a patient educational tutor. Subject: {s}. Topic: {t}. Explain clearly, step by step, with an example.'},{'role':'user','content':prompt}]},timeout=30);res.raise_for_status();reply=res.json()['choices'][0]['message']['content']
                except Exception as e:reply=f'Live service unavailable ({type(e).__name__}). Try reviewing the topic notes and asking a more focused question.'
            else:
                note=NOTES.get((s,t)) if t!='Auto-detect' else None
                note=note or next((v for (sub,top),v in NOTES.items() if sub==s),'Tell me the topic and what part is difficult, and I will help you break it down.')
                reply=note+'\n\nTry this: explain the idea in your own words, then solve one practice question.'
            conn.execute('INSERT INTO chats(learner_id,prompt,response,created_at) VALUES(?,?,?,?)',(u['id'],prompt,reply,datetime.now().isoformat()));conn.commit();st.markdown('### Tutor response');st.write(reply)
        if not api_key:st.info('Guided tutor mode is active. Add OPENAI_API_KEY in Streamlit Secrets for open-ended live AI tutoring.')
    elif page=='Subjects & Notes':
        st.header('📚 Explore study library');s=st.selectbox('Subject',u['subjects']);t=st.selectbox('Topic',list(SUBJECTS[s]));st.subheader(t);st.write(NOTES[(s,t)])
        st.markdown('**Quick revision:**');st.checkbox('I can explain the main idea.',key='rev_a');st.checkbox('I can solve a basic example.',key='rev_b')
    elif page=='Practice Quiz':
        st.header('🧠 Practice quiz');s=st.selectbox('Subject',u['subjects']);t=st.selectbox('Topic',list(SUBJECTS[s]));questions=SUBJECTS[s][t]
        with st.form('quiz'):
            answers=[]
            for i,(q,opts,correct,explain) in enumerate(questions):answers.append(st.radio(f'{i+1}. {q}',opts,key=f'q_{s}_{t}_{i}',index=None))
            submit=st.form_submit_button('Submit answers',type='primary')
        if submit:
            score=sum(ans==item[1][item[2]] for ans,item in zip(answers,questions))
            conn.execute('INSERT INTO attempts(learner_id,subject,topic,score,total,attempted_at) VALUES(?,?,?,?,?,?)',(u['id'],s,t,score,len(questions),datetime.now().isoformat()));conn.commit()
            st.success(f'Score: {score}/{len(questions)}')
            for i,(q,opts,correct,explain) in enumerate(questions):
                with st.expander(f'Question {i+1} · '+('Correct' if answers[i]==opts[correct] else 'Review')):
                    st.write(q);st.write('Your answer: '+str(answers[i]));st.write('Correct answer: '+opts[correct]);st.caption(explain)
    else:
        st.header('📈 My progress');rows=conn.execute('SELECT subject,topic,score,total,attempted_at FROM attempts WHERE learner_id=? ORDER BY id DESC',(u['id'],)).fetchall()
        if not rows:st.info('Your learning history starts here. Complete a quiz to see your progress.')
        else:
            df=pd.DataFrame(rows,columns=['Subject','Topic','Score','Total','Attempted']);df['Percentage']=(df.Score/df.Total*100).round(1)
            a,b,c=st.columns(3);a.metric('Average score',f"{df.Percentage.mean():.1f}%");b.metric('Quiz attempts',len(df));c.metric('Topics practised',df.Topic.nunique())
            st.line_chart(df.iloc[::-1].set_index('Attempted')['Percentage']);st.dataframe(df,use_container_width=True,hide_index=True)
