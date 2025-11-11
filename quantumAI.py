"""
Quantum Mind AI
A specialized AI that answers questions about quantum mechanics with deep understanding
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import json
import re

app = Flask(__name__)
CORS(app)

class QuantumMindAI:
    def __init__(self):
        self.quantum_knowledge_base = self._build_knowledge_base()
        self.conversation_history = []
        
    def _build_knowledge_base(self):
        """Comprehensive knowledge base about quantum mechanics"""
        return {
            "basic_concepts": {
                "wave-particle duality": {
                    "explanation": "Quantum objects like electrons exhibit both wave-like and particle-like properties. This means they can behave as discrete particles in some experiments and as continuous waves in others.",
                    "key_points": [
                        "Demonstrated by the double-slit experiment",
                        "Challenges classical physics concepts",
                        "Fundamental to quantum theory"
                    ],
                    "mathematical_formalism": "ψ(x,t) - wave function description"
                },
                "superposition": {
                    "explanation": "A quantum system can exist in multiple states simultaneously until measured. This is famously illustrated by Schrödinger's cat being both alive and dead.",
                    "key_points": [
                        "Quantum states are linear combinations of basis states",
                        "Collapses to definite state upon measurement",
                        "Basis for quantum computing"
                    ],
                    "example": "Qubit: α|0⟩ + β|1⟩"
                },
                "quantum entanglement": {
                    "explanation": "When particles become interconnected, the state of one instantly influences the state of another, regardless of distance. Einstein called this 'spooky action at a distance'.",
                    "key_points": [
                        "Violates local realism",
                        "Fundamental for quantum cryptography",
                        "Demonstrated in Bell test experiments"
                    ],
                    "significance": "Enables quantum teleportation and superdense coding"
                }
            },
            
            "quantum_mechanics_framework": {
                "schrodinger_equation": {
                    "explanation": "The fundamental equation describing how quantum states evolve over time: iℏ∂ψ/∂t = Ĥψ",
                    "components": [
                        "i: imaginary unit",
                        "ℏ: reduced Planck's constant",
                        "Ĥ: Hamiltonian operator",
                        "ψ: wave function"
                    ],
                    "significance": "Predicts probability distributions for particle positions"
                },
                "heisenberg_uncertainty": {
                    "explanation": "It's impossible to simultaneously know certain pairs of properties with arbitrary precision, like position and momentum: ΔxΔp ≥ ℏ/2",
                    "implications": [
                        "Fundamental limit to measurement precision",
                        "Not due to measurement apparatus limitations",
                        "Intrinsic property of quantum systems"
                    ]
                },
                "quantum_tunneling": {
                    "explanation": "Quantum particles can pass through energy barriers that would be impossible to cross according to classical physics.",
                    "applications": [
                        "Nuclear fusion in stars",
                        "Scanning tunneling microscopes",
                        "Flash memory devices"
                    ]
                }
            },
            
            "advanced_topics": {
                "quantum_field_theory": {
                    "explanation": "Framework combining quantum mechanics with special relativity, describing particles as excited states of underlying fields.",
                    "theories": ["QED", "QCD", "Electroweak theory"]
                },
                "quantum_computing": {
                    "explanation": "Uses quantum bits (qubits) that can be in superposition states, enabling parallel computation for certain problems.",
                    "algorithms": [
                        "Shor's algorithm for factorization",
                        "Grover's algorithm for search",
                        "Quantum Fourier transform"
                    ]
                },
                "quantum_interpretations": {
                    "copenhagen": "Wave function collapse upon measurement",
                    "many_worlds": "All possibilities occur in parallel universes",
                    "pilot_wave": "Hidden variables guide particle motion"
                }
            },
            
            "mathematical_framework": {
                "hilbert_space": "Abstract vector space for quantum states",
                "operators": "Mathematical objects representing observables",
                "commutators": "[A,B] = AB - BA, fundamental to uncertainty relations",
                "eigenvalues": "Possible measurement outcomes"
            }
        }
    
    def _calculate_quantum_probability(self, state_vector):
        """Calculate probabilities from quantum state amplitudes"""
        if not state_vector:
            return None
        
        probabilities = [abs(amplitude)**2 for amplitude in state_vector]
        total = sum(probabilities)
        
        if total > 0:
            return [p/total for p in probabilities]
        return probabilities
    
    def _analyze_question(self, question):
        """Analyze the question to determine the specific quantum topic"""
        question_lower = question.lower()
        
        # Topic detection patterns
        patterns = {
            "superposition": ["superposition", "both states", "schrodinger", "cat"],
            "entanglement": ["entanglement", "spooky", "einstein", "correlation", "bell"],
            "uncertainty": ["uncertainty", "heisenberg", "measurement", "precision"],
            "wave_function": ["wave function", "psi", "ψ", "probability amplitude"],
            "quantum_computing": ["quantum computer", "qubit", "quantum algorithm", "shor", "grover"],
            "tunneling": ["tunneling", "barrier", "alpha decay"],
            "basics": ["what is quantum", "introduction", "basic", "beginner", "explain like"],
            "mathematics": ["equation", "calculate", "formula", "math", "derivation"]
        }
        
        detected_topics = []
        for topic, keywords in patterns.items():
            if any(keyword in question_lower for keyword in keywords):
                detected_topics.append(topic)
        
        return detected_topics if detected_topics else ["general"]
    
    def _generate_detailed_explanation(self, topic, subtopic=None):
        """Generate comprehensive explanations for quantum topics"""
        if topic in self.quantum_knowledge_base:
            if subtopic and subtopic in self.quantum_knowledge_base[topic]:
                content = self.quantum_knowledge_base[topic][subtopic]
                explanation = f"**{subtopic.replace('_', ' ').title()}**\n\n{content['explanation']}\n\n"
                
                if 'key_points' in content:
                    explanation += "Key Points:\n"
                    for point in content['key_points']:
                        explanation += f"• {point}\n"
                    explanation += "\n"
                
                if 'mathematical_formalism' in content:
                    explanation += f"Mathematical Formalism: {content['mathematical_formalism']}\n\n"
                
                if 'applications' in content:
                    explanation += "Real-world Applications:\n"
                    for app in content['applications']:
                        explanation += f"• {app}\n"
                
                return explanation
            
            # Return overview of the entire topic
            overview = f"**{topic.replace('_', ' ').title()}**\n\n"
            for subtopic_name, content in self.quantum_knowledge_base[topic].items():
                overview += f"• {subtopic_name.replace('_', ' ').title()}: {content['explanation'][:100]}...\n"
            
            return overview
        
        return "I need to research this aspect of quantum mechanics further. Could you clarify which specific concept you're interested in?"
    
    def _provide_mathematical_insight(self, concept):
        """Provide mathematical details for quantum concepts"""
        math_insights = {
            "schrodinger_equation": {
                "time_dependent": "iℏ∂ψ/∂t = Ĥψ",
                "time_independent": "Ĥψ = Eψ",
                "interpretation": "Describes how quantum states evolve deterministically until measurement"
            },
            "wave_function": {
                "definition": "ψ(x,t): Complex-valued probability amplitude",
                "normalization": "∫|ψ(x,t)|²dx = 1",
                "physical_meaning": "|ψ(x,t)|² gives probability density"
            },
            "operators": {
                "position": "x̂ = x",
                "momentum": "p̂ = -iℏ∂/∂x",
                "hamiltonian": "Ĥ = p̂²/2m + V(x)"
            }
        }
        
        return math_insights.get(concept, "Mathematical formalism available for advanced topics.")
    
    def process_question(self, question, user_context=None):
        """Main method to process quantum mechanics questions"""
        if not question or len(question.strip()) == 0:
            return "Please ask a question about quantum mechanics. I'm here to help you understand this fascinating field!"
        
        # Store conversation history
        self.conversation_history.append({"role": "user", "content": question})
        
        # Analyze the question
        detected_topics = self._analyze_question(question)
        primary_topic = detected_topics[0]
        
        # Generate response based on detected topics
        if primary_topic == "superposition":
            response = self._generate_detailed_explanation("basic_concepts", "superposition")
            response += "\n\nMathematical Insight: A quantum state |ψ⟩ = α|0⟩ + β|1⟩ where |α|² + |β|² = 1"
            
        elif primary_topic == "entanglement":
            response = self._generate_detailed_explanation("basic_concepts", "quantum_entanglement")
            response += "\n\nExample: Two entangled photons have correlated polarizations regardless of distance."
            
        elif primary_topic == "uncertainty":
            response = self._generate_detailed_explanation("quantum_mechanics_framework", "heisenberg_uncertainty")
            response += "\n\nMathematical Expression: ΔxΔp ≥ ℏ/2"
            
        elif primary_topic == "quantum_computing":
            response = self._generate_detailed_explanation("advanced_topics", "quantum_computing")
            response += "\n\nKey Advantage: Exponential speedup for specific problems like factorization and database search."
            
        elif primary_topic == "basics":
            response = "**Introduction to Quantum Mechanics**\n\n"
            response += "Quantum mechanics is the physics of the very small - atoms, electrons, photons. It describes nature at atomic and subatomic scales where classical physics fails.\n\n"
            response += "Core Principles:\n"
            response += "• Wave-particle duality\n• Superposition\n• Entanglement\n• Quantization\n• Uncertainty\n\n"
            response += "These principles lead to fascinating phenomena that defy classical intuition but are experimentally verified."
            
        elif primary_topic == "mathematics":
            response = "**Mathematical Framework of Quantum Mechanics**\n\n"
            response += "Quantum mechanics uses sophisticated mathematical tools:\n\n"
            response += "• Hilbert Spaces: State vectors live here\n"
            response += "• Linear Operators: Represent observables\n"
            response += "• Eigenvalues: Possible measurement outcomes\n"
            response += "• Commutators: [A,B] = AB - BA\n"
            response += "• Probability Amplitudes: Complex numbers whose squared magnitudes give probabilities"
            
        else:
            response = self._generate_detailed_explanation("basic_concepts")
            response += "\n\nPlease feel free to ask about specific quantum phenomena like superposition, entanglement, or uncertainty principle!"
        
        # Add contextual help
        if user_context and "student" in user_context.lower():
            response += "\n\n**Student Tip**: Focus on understanding the core concepts rather than memorizing equations. The physical meaning is more important than the mathematical formalism at first."
        
        # Store and return response
        self.conversation_history.append({"role": "assistant", "content": response})
        
        return response

# Initialize the AI
quantum_ai = QuantumMindAI()

# API Routes
@app.route('/api/quantum/ask', methods=['POST'])
def ask_quantum_question():
    """Endpoint for asking quantum mechanics questions"""
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                'error': 'Please provide a question in the request body',
                'example_questions': [
                    "What is quantum superposition?",
                    "Explain quantum entanglement",
                    "How does the uncertainty principle work?",
                    "What is wave-particle duality?"
                ]
            }), 400
        
        question = data['question']
        user_context = data.get('context', '')
        
        response = quantum_ai.process_question(question, user_context)
        
        return jsonify({
            'question': question,
            'response': response,
            'topics_covered': quantum_ai._analyze_question(question),
            'timestamp': np.datetime64('now').astype(str)
        })
    
    except Exception as e:
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

@app.route('/api/quantum/topics', methods=['GET'])
def get_quantum_topics():
    """Get available quantum mechanics topics"""
    topics = {}
    for category, contents in quantum_ai.quantum_knowledge_base.items():
        topics[category] = list(contents.keys())
    
    return jsonify({
        'available_topics': topics,
        'suggested_questions': [
            "What is quantum superposition?",
            "Explain Heisenberg's uncertainty principle",
            "How does quantum entanglement work?",
            "What is wave-function collapse?",
            "How do quantum computers work?"
        ]
    })

@app.route('/api/quantum/conversation', methods=['GET'])
def get_conversation_history():
    """Get the conversation history"""
    return jsonify({
        'conversation_history': quantum_ai.conversation_history[-10:],  # Last 10 exchanges
        'total_exchanges': len(quantum_ai.conversation_history)
    })

@app.route('/api/quantum/calculate/probability', methods=['POST'])
def calculate_probabilities():
    """Calculate quantum probabilities from state vector"""
    try:
        data = request.get_json()
        state_vector = data.get('state_vector', [])
        
        if not state_vector:
            return jsonify({'error': 'Please provide a state vector'}), 400
        
        probabilities = quantum_ai._calculate_quantum_probability(state_vector)
        
        return jsonify({
            'state_vector': state_vector,
            'probabilities': probabilities,
            'normalized': True if probabilities else False,
            'interpretation': '|amplitude|² gives probability of measuring corresponding state'
        })
    
    except Exception as e:
        return jsonify({'error': f'Calculation error: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Quantum Mind AI',
        'knowledge_base_size': sum(len(category) for category in quantum_ai.quantum_knowledge_base.values())
    })

# Example usage and test client
if __name__ == '__main__':
    print("🌌 Quantum Mind AI Server Starting...")
    print("Available Endpoints:")
    print("POST /api/quantum/ask - Ask quantum mechanics questions")
    print("GET  /api/quantum/topics - Get available topics")
    print("GET  /api/quantum/conversation - Get conversation history")
    print("POST /api/quantum/calculate/probability - Calculate quantum probabilities")
    print("GET  /api/health - Health check")
    print("\nExample questions to try:")
    print("• What is quantum superposition?")
    print("• Explain quantum entanglement")
    print("• How does the uncertainty principle work?")
    
    # Test the AI
    test_questions = [
        "What is quantum superposition?",
        "Explain entanglement in simple terms",
        "How do quantum computers work?"
    ]
    
    for question in test_questions:
        print(f"\nTesting: {question}")
        response = quantum_ai.process_question(question)
        print(f"Response: {response[:100]}...")
    
    # Start the Flask server
    app.run(host='0.0.0.0', port=5000, debug=True)

