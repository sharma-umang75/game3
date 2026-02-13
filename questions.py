import json
import uuid
from database import get_db_connection, get_all_questions, save_answer, save_guess, get_user_answers, get_user_guesses, get_answered_users_count, get_guessed_users_count, update_game_status, get_user_by_id, get_game_by_id, get_game_questions

def load_sample_questions():
    """Load sample questions into the database"""
    sample_questions = [
        {
            "id": str(uuid.uuid4()),
            "question_text": "What is your favorite color?",
            "options": json.dumps(["Red", "Blue", "Green", "Yellow"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What is your ideal vacation destination?",
            "options": json.dumps(["Beach", "Mountains", "City", "Countryside"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What is your favorite season?",
            "options": json.dumps(["Spring", "Summer", "Fall", "Winter"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What is your preferred way to relax?",
            "options": json.dumps(["Reading", "Watching TV", "Exercise", "Meditation"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What is your favorite type of food?",
            "options": json.dumps(["Italian", "Chinese", "Mexican", "Indian"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What time of day are you most productive?",
            "options": json.dumps(["Early Morning", "Late Morning", "Afternoon", "Evening"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite movie genre?",
            "options": json.dumps(["Comedy", "Action", "Drama", "Horror"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred social setting?",
            "options": json.dumps(["Large Party", "Small Gathering", "One-on-One", "Alone"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your dream job?",
            "options": json.dumps(["Artist", "Teacher", "Doctor", "Entrepreneur"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite hobby?",
            "options": json.dumps(["Sports", "Music", "Art", "Gaming"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred weather?",
            "options": json.dumps(["Sunny", "Rainy", "Cloudy", "Snowy"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite animal?",
            "options": json.dumps(["Dog", "Cat", "Bird", "Fish"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred music genre?",
            "options": json.dumps(["Pop", "Rock", "Jazz", "Classical"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite subject?",
            "options": json.dumps(["Math", "Science", "History", "Art"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred way to exercise?",
            "options": json.dumps(["Running", "Swimming", "Yoga", "Weightlifting"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite holiday?",
            "options": json.dumps(["Christmas", "Birthday", "New Year", "Thanksgiving"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred learning style?",
            "options": json.dumps(["Visual", "Auditory", "Kinesthetic", "Reading"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite drink?",
            "options": json.dumps(["Coffee", "Tea", "Juice", "Water"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred transportation?",
            "options": json.dumps(["Car", "Bicycle", "Public Transit", "Walking"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite book genre?",
            "options": json.dumps(["Fiction", "Non-Fiction", "Mystery", "Romance"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred weekend activity?",
            "options": json.dumps(["Sleeping In", "Going Out", "Staying Home", "Outdoor Activities"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite sport to watch?",
            "options": json.dumps(["Football", "Basketball", "Soccer", "Tennis"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred phone usage?",
            "options": json.dumps(["Social Media", "Gaming", "Productivity", "Communication"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your favorite type of movie?",
            "options": json.dumps(["Comedy", "Action", "Romance", "Thriller"])
        },
        {
            "id": str(uuid.uuid4()),
            "question_text": "What's your preferred way to celebrate?",
            "options": json.dumps(["Big Party", "Quiet Dinner", "Gift Exchange", "Travel"])
        }
    ]
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    for question in sample_questions:
        cursor.execute('INSERT OR IGNORE INTO questions (id, question_text, options) VALUES (?, ?, ?)', 
                      (question["id"], question["question_text"], question["options"]))
    
    conn.commit()
    conn.close()

def show_answering_phase(game_id, current_user_id):
    """Display the answering phase - one question at a time"""
    import streamlit as st
    from database import get_game_questions
    
    st.subheader("Answer the Questions")
    
    # Debug information
    with st.expander("Debug Info - Answering Phase"):
        st.write(f"Current User ID: {current_user_id}")
        st.write(f"Current Question Index: {st.session_state.current_question_index}")
        st.write(f"Current Batch Index: {st.session_state.current_batch_index}")
    
    # Get questions for this specific game (already filtered by batch)
    questions = get_game_questions(game_id)
    total_questions = len(questions)
    
    if total_questions == 0:
        st.error("No questions available for this batch!")
        return
    
    # Display batch information
    st.write(f"**Answering {total_questions} questions**")
    st.write(f"Question {st.session_state.current_question_index + 1} of {total_questions}")
    
    # Check if we've completed all questions
    if st.session_state.current_question_index >= total_questions:
        # All questions completed - check if both users are done
        from database import get_answered_users_count
        answered_users = get_answered_users_count(game_id)
        
        st.write(f"DEBUG: Answered users count: {answered_users}")
        
        if answered_users == 2:
            # Both users completed - move to guessing phase
            from database import update_game_status
            update_game_status(game_id, "guessing")
            st.session_state.current_question_index = 0  # Reset for guessing phase
            st.success("Both users completed all answers! Moving to guessing phase.")
            st.rerun()
        else:
            st.success("✅ You completed all answers! Waiting for your partner...")
            return
    
    # Get current question
    question = questions[st.session_state.current_question_index]
    question_id, question_text, options_json, created_at = question
    options = json.loads(options_json)
    
    st.write(f"**Question {st.session_state.current_question_index + 1}:** {question_text}")
    
    # Check if already answered
    existing_answer = st.session_state.user_answers.get(question_id)
    default_index = existing_answer if existing_answer is not None else 0
    
    selected_option = st.radio(
        "Choose your answer:", 
        options, 
        key=f"answer_{question_id}",
        index=default_index
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Previous Question", disabled=st.session_state.current_question_index == 0):
            st.session_state.current_question_index -= 1
            st.rerun()
    
    with col2:
        if st.button("Next Question"):
            # Save answer
            option_index = options.index(selected_option)
            save_answer(game_id, current_user_id, question_id, option_index)
            st.session_state.user_answers[question_id] = option_index
            
            # Move to next question
            if st.session_state.current_question_index < total_questions - 1:
                st.session_state.current_question_index += 1
                st.rerun()
            else:
                # All questions completed - check if both users are done
                from database import get_answered_users_count
                answered_users = get_answered_users_count(game_id)
                
                if answered_users == 2:
                    from database import update_game_status
                    update_game_status(game_id, "guessing")
                    st.session_state.current_question_index = 0  # Reset for guessing phase
                    st.success("Both users completed all answers! Moving to guessing phase.")
                    st.rerun()
                else:
                    st.success("All answers completed! Waiting for your partner...")
    
    # Progress bar
    progress = (st.session_state.current_question_index + 1) / total_questions
    st.progress(progress)
    st.write(f"Progress: {st.session_state.current_question_index + 1}/{total_questions} questions")

def show_guessing_phase(game_id, current_user_id, partner_id):
    """Display the guessing phase - one question at a time"""
    import streamlit as st
    from database import get_game_questions, get_user_guesses, get_game_by_id, update_game_status
    
    st.subheader("Guess Your Partner's Answers")
    
    # Get questions for this specific game (already filtered by batch)
    questions = get_game_questions(game_id)
    total_questions = len(questions)
    
    if total_questions == 0:
        st.error("No questions available for this batch!")
        return
    
    # Get user IDs from game
    game = get_game_by_id(game_id)
    if game:
        _, user1_id, user2_id, _, batch_index, _ = game
    else:
        st.error("Game not found!")
        return
    
    # Check if both users have completed guessing
    user1_guesses = get_user_guesses(game_id, user1_id)
    user2_guesses = get_user_guesses(game_id, user2_id)
    if len(user1_guesses) == total_questions and len(user2_guesses) == total_questions:
        # Both completed - move to results
        update_game_status(game_id, "completed")
        st.success("Both users completed all guesses! Moving to results phase.")
        st.rerun()
    
    # Debug information
    with st.expander("Debug Info - Guessing Phase"):
        st.write(f"Current User ID: {current_user_id}")
        st.write(f"Partner ID: {partner_id}")
        st.write(f"Current Question Index: {st.session_state.current_question_index}")
        st.write(f"Current Batch Index: {st.session_state.current_batch_index}")
    
    # Display batch information
    st.write(f"**Guessing {total_questions} answers**")
    st.write(f"Question {st.session_state.current_question_index + 1} of {total_questions}")
    
    existing_guesses = get_user_guesses(game_id, current_user_id)
    
    # Check if we've completed all questions
    if st.session_state.current_question_index >= total_questions:
        # All questions completed - check if both users are done
        user1_guesses = get_user_guesses(game_id, user1_id)
        user2_guesses = get_user_guesses(game_id, user2_id)
        
        st.write(f"DEBUG: User1 guesses count: {len(user1_guesses)}")
        st.write(f"DEBUG: User2 guesses count: {len(user2_guesses)}")
        st.write(f"DEBUG: Total questions: {total_questions}")
        
        if len(user1_guesses) == total_questions and len(user2_guesses) == total_questions:
            # Both users completed - move to results phase
            from database import update_game_status
            update_game_status(game_id, "completed")
            st.session_state.current_question_index = 0  # Reset for results phase
            st.success("Both users completed all guesses! Moving to results phase.")
            st.rerun()
        else:
            st.success("✅ You completed all guesses! Waiting for your partner...")
            return
    
    # Get current question
    question = questions[st.session_state.current_question_index]
    question_id, question_text, options_json, created_at = question
    options = json.loads(options_json)
    
    st.write(f"**Question {st.session_state.current_question_index + 1}:** {question_text}")
    st.write("What do you think your partner chose?")
    
    # Check if already guessed
    existing_guess = next((guess[1] for guess in existing_guesses if guess[0] == question_id), None)
    default_index = existing_guess if existing_guess is not None and existing_guess < len(options) else 0
    
    selected_option = st.radio(
        "Make your guess:", 
        options, 
        key=f"guess_{question_id}_{current_user_id}",
        index=default_index
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Previous Question", disabled=st.session_state.current_question_index == 0):
            st.session_state.current_question_index -= 1
            st.rerun()
    
    with col2:
        if st.button("Next Question"):
            # Save guess
            option_index = options.index(selected_option)
            save_guess(game_id, current_user_id, question_id, option_index)
            
            # Move to next question
            if st.session_state.current_question_index < total_questions - 1:
                st.session_state.current_question_index += 1
                st.rerun()
            else:
                # All questions completed - check if both users are done
                user1_guesses = get_user_guesses(game_id, user1_id)
                user2_guesses = get_user_guesses(game_id, user2_id)
                
                if len(user1_guesses) == total_questions and len(user2_guesses) == total_questions:
                    from database import update_game_status
                    update_game_status(game_id, "completed")
                    st.session_state.current_question_index = 0  # Reset for results phase
                    st.success("Both users completed all guesses! Moving to results phase.")
                    st.rerun()
                else:
                    st.success("All guesses completed! Waiting for your partner...")
    
    # Progress bar
    progress = (st.session_state.current_question_index + 1) / total_questions
    st.progress(progress)
    st.write(f"Progress: {st.session_state.current_question_index + 1}/{total_questions} questions")

def show_results_phase(game_id, current_user_id, partner_id, user1_id, user2_id):
    """Display results for the completed game"""
    import streamlit as st
    from database import get_game_questions, get_user_answers, get_user_guesses
    
    st.subheader("Game Results!")
    
    # Get questions for this specific game (already filtered by batch)
    questions = get_game_questions(game_id)
    total_questions = len(questions)
    
    if total_questions == 0:
        st.error("No questions available for this batch!")
        return
    
    # Display batch information
    st.write(f"**Results for {total_questions} questions**")
    
    # Get answers and guesses
    question_ids = [q[0] for q in questions]
    user1_answers = {q_id: ans for q_id, ans in get_user_answers(game_id, user1_id) if q_id in question_ids}
    user2_answers = {q_id: ans for q_id, ans in get_user_answers(game_id, user2_id) if q_id in question_ids}
    user1_guesses = {q_id: guess for q_id, guess in get_user_guesses(game_id, user1_id) if q_id in question_ids}
    user2_guesses = {q_id: guess for q_id, guess in get_user_guesses(game_id, user2_id) if q_id in question_ids}
    
    # Debug info
    with st.expander("Debug Info - Results"):
        st.write(f"Total questions: {total_questions}")
        st.write(f"User1 answers: {len(user1_answers)}")
        st.write(f"User2 answers: {len(user2_answers)}")
        st.write(f"User1 guesses: {len(user1_guesses)}")
        st.write(f"User2 guesses: {len(user2_guesses)}")
        st.write(f"Question IDs: {question_ids}")
    
    # Calculate scores
    user1_correct_guesses = sum(1 for q_id, guess in user1_guesses.items() 
                               if user2_answers.get(q_id) == guess)
    user2_correct_guesses = sum(1 for q_id, guess in user2_guesses.items() 
                               if user1_answers.get(q_id) == guess)
    
    # Display scores
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Your Correct Guesses", user1_correct_guesses if current_user_id == user1_id else user2_correct_guesses)
    with col2:
        st.metric("Partner's Correct Guesses", user2_correct_guesses if current_user_id == user1_id else user1_correct_guesses)
    
    # Display detailed results
    for i, question in enumerate(questions):
        question_id, question_text, options_json, created_at = question
        options = json.loads(options_json)
        
        with st.expander(f"Question {i+1}: {question_text}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Your Answer:**")
                if current_user_id == user1_id:
                    user_answer = user1_answers.get(question_id)
                    user_guess = user1_guesses.get(question_id)
                    partner_answer = user2_answers.get(question_id)
                else:
                    user_answer = user2_answers.get(question_id)
                    user_guess = user2_guesses.get(question_id)
                    partner_answer = user1_answers.get(question_id)
                
                if user_answer is not None:
                    st.write(f"- You selected: **{options[user_answer]}**")
                    if user_guess is not None:
                        st.write(f"- You guessed partner would select: **{options[user_guess]}**")
                        if user_guess == partner_answer:
                            st.success("✓ Correct guess!")
                        else:
                            st.error(f"✗ Wrong! Partner selected: {options[partner_answer]}")
            
            with col2:
                st.write("**Partner's Answer:**")
                if partner_answer is not None:
                    st.write(f"- Partner selected: **{options[partner_answer]}**")
                    if current_user_id == user1_id:
                        partner_guess = user2_guesses.get(question_id)
                    else:
                        partner_guess = user1_guesses.get(question_id)
                    
                    if partner_guess is not None:
                        st.write(f"- Partner guessed you would select: **{options[partner_guess]}**")
                        if partner_guess == user_answer:
                            st.success("✓ Correct guess!")
                        else:
                            st.error(f"✗ Wrong! You selected: {options[user_answer]}")
    
    # Play Again button
    st.markdown("---")
    st.write("🎉 **Game Completed!**")
    
    if st.button("🔄 Play Again", key="play_again", type="primary"):
        st.session_state.current_game = None
        st.session_state.current_question_index = 0
        st.session_state.current_batch_index = 0
        st.session_state.user_answers = {}
        st.session_state.user_guesses = {}
        st.rerun()

def initialize_questions_if_empty():
    """Initialize sample questions if database is empty"""
    if len(get_all_questions()) == 0:
        load_sample_questions()
