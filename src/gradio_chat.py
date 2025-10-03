#!/usr/bin/env python3
"""
LFM2-350M Multilingual Interactive Chat Interface
A beautiful web interface for Liquid AI's LFM2-350M language model with full i18n support
"""

import gradio as gr
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import time
import threading
import os
from typing import List, Tuple, Optional

# Import internationalization module
from i18n import i18n, t

class LFM2ChatBot:
    """LFM2-350M Chat Bot with multilingual support"""
    
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.chat_history = []
        self.current_language = "en"
        self.load_model()
    
    def load_model(self):
        """Load LFM2-350M model"""
        try:
            print(f"🔄 {t('chat.model_loading')}")
            model_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "model")
            self.model = AutoModelForCausalLM.from_pretrained(
                model_path,
                device_map="auto",
                torch_dtype=torch.bfloat16,
            )
            self.tokenizer = AutoTokenizer.from_pretrained(model_path)
            print(f"✅ {t('chat.model_loaded')}")
            return f"✅ {t('chat.model_loaded')}"
        except Exception as e:
            error_msg = f"❌ {t('chat.model_error')}: {str(e)}"
            print(error_msg)
            return error_msg
    
    def generate_response(self, message: str, temperature: float, max_tokens: int, 
                         min_p: float, repetition_penalty: float, system_prompt: str) -> str:
        """Generate model response"""
        if not self.model or not self.tokenizer:
            return f"❌ {t('chat.no_model')}"
        
        try:
            # Build complete conversation history
            messages = []
            if system_prompt.strip():
                messages.append({"role": "system", "content": system_prompt})
            
            # Add conversation history (keep recent 10 rounds)
            recent_history = self.chat_history[-10:] if len(self.chat_history) > 10 else self.chat_history
            for user_msg, assistant_msg in recent_history:
                messages.append({"role": "user", "content": user_msg})
                messages.append({"role": "assistant", "content": assistant_msg})
            
            # Add current message
            messages.append({"role": "user", "content": message})
            
            # Apply chat template
            input_ids = self.tokenizer.apply_chat_template(
                messages,
                add_generation_prompt=True,
                return_tensors="pt",
                tokenize=True,
            ).to(self.model.device)
            
            # Generate response
            with torch.no_grad():
                output = self.model.generate(
                    input_ids,
                    do_sample=True,
                    temperature=temperature,
                    min_p=min_p,
                    repetition_penalty=repetition_penalty,
                    max_new_tokens=max_tokens,
                    pad_token_id=self.tokenizer.eos_token_id,
                )
            
            # Decode response
            full_response = self.tokenizer.decode(output[0], skip_special_tokens=False)
            
            # Extract assistant response part
            if "<|im_start|>assistant" in full_response:
                response = full_response.split("<|im_start|>assistant\n")[-1]
                response = response.split("<|im_end|>")[0].strip()
            else:
                response = t('chat.generation_error')
            
            return response
            
        except Exception as e:
            return f"❌ {t('chat.generation_error')}: {str(e)}"
    
    def chat(self, message: str, history: List[List[str]], temperature: float, 
            max_tokens: int, min_p: float, repetition_penalty: float, 
            system_prompt: str) -> Tuple[List[List[str]], str]:
        """Handle chat conversation"""
        if not message.strip():
            return history, ""
        
        # Generate response
        bot_response = self.generate_response(message, temperature, max_tokens, 
                                            min_p, repetition_penalty, system_prompt)
        
        # Update conversation history
        self.chat_history.append((message, bot_response))
        history.append([message, bot_response])
        
        return history, ""
    
    def clear_history(self):
        """Clear conversation history"""
        self.chat_history = []
        return []

class MultilingualChatInterface:
    """Multilingual Chat Interface"""
    
    def __init__(self):
        self.chatbot = LFM2ChatBot()
        self.demo = None
        self.components = {}
        self.current_language = i18n.get_current_language()
        self.create_interface()
    
    def change_language(self, language_choice: str) -> Tuple:
        """Change interface language"""
        # Extract language code from choice
        lang_code = i18n.get_language_code_from_choice(language_choice)
        i18n.set_language(lang_code)
        self.current_language = lang_code
        
        # Update all interface text
        return self.update_interface_language()
    
    def update_interface_language(self) -> Tuple:
        """Update all interface text to current language"""
        # Return updated text for all components
        return (
            # Header
            f"# {t('app.title')}\n\n{t('app.description')}\n\n{t('app.features.title')}\n"
            f"- {t('app.features.fast_inference')}\n"
            f"- {t('app.features.multilingual')}\n"
            f"- {t('app.features.smart_chat')}\n"
            f"- {t('app.features.edge_optimized')}\n"
            f"- {t('app.features.beautiful_ui')}\n"
            f"- {t('app.features.easy_setup')}",
            
            # Chat interface
            gr.update(label=t('chat.title')),
            gr.update(label=t('chat.input_placeholder'), placeholder=t('chat.input_placeholder')),
            gr.update(value=t('chat.send_button')),
            gr.update(value=t('chat.clear_button')),
            gr.update(value=t('chat.reload_button')),
            
            # Settings
            f"### {t('settings.title')}",
            gr.update(label=t('settings.system_prompt.title'), 
                     value=i18n.get_system_prompt_default(),
                     placeholder=i18n.get_system_prompt_default()),
            gr.update(label=t('settings.parameters.temperature.label'),
                     info=t('settings.parameters.temperature.info')),
            gr.update(label=t('settings.parameters.max_tokens.label'),
                     info=t('settings.parameters.max_tokens.info')),
            gr.update(label=t('settings.parameters.min_p.label'),
                     info=t('settings.parameters.min_p.info')),
            gr.update(label=t('settings.parameters.repetition_penalty.label'),
                     info=t('settings.parameters.repetition_penalty.info')),
            
            # Model info
            f"### {t('model_info.title')}\n"
            f"- {t('model_info.model')}\n"
            f"- {t('model_info.parameters')}\n"
            f"- {t('model_info.architecture')}\n"
            f"- {t('model_info.context')}\n"
            f"- {t('model_info.precision')}\n"
            f"- {t('model_info.languages')}",
            
            # Help
            f"### {t('help.title')}\n"
            f"- {t('help.deployment_guide')}\n"
            f"- {t('help.examples')}\n"
            f"- {t('help.github')}\n"
            f"- {t('help.model_card')}",
            
            # Notification
            gr.update(value=t('notifications.language_changed'), visible=True)
        )
    
    def create_interface(self):
        """Create the Gradio interface"""
        # Custom CSS for better multilingual support
        custom_css = """
        .container { max-width: 1400px; margin: auto; }
        .chat-container { border-radius: 10px; }
        .header { text-align: center; margin-bottom: 20px; }
        .rtl { direction: rtl; text-align: right; }
        .language-selector { margin-bottom: 15px; }
        .model-info { background: #f5f5f5; padding: 10px; border-radius: 5px; }
        .notification { margin-top: 10px; }
        """
        
        with gr.Blocks(
            title=f"🤖 {t('app.title')}",
            theme=gr.themes.Soft(primary_hue="blue"),
            css=custom_css
        ) as demo:
            
            # Language Selector (Always at top)
            with gr.Row():
                with gr.Column(scale=3):
                    language_selector = gr.Dropdown(
                        choices=i18n.get_language_choices(),
                        value=f"{i18n.get_language_info()['flag']} {i18n.get_language_info()['native']} ({i18n.get_language_info()['name']})",
                        label=t('settings.language.title'),
                        interactive=True,
                        elem_classes="language-selector"
                    )
                with gr.Column(scale=1):
                    notification = gr.Textbox(
                        value="",
                        visible=False,
                        elem_classes="notification"
                    )
            
            # Header and Description
            header_md = gr.Markdown(
                f"""
                # {t('app.title')}
                
                {t('app.description')}
                
                {t('app.features.title')}
                - {t('app.features.fast_inference')}
                - {t('app.features.multilingual')}
                - {t('app.features.smart_chat')}
                - {t('app.features.edge_optimized')}
                - {t('app.features.beautiful_ui')}
                - {t('app.features.easy_setup')}
                """,
                elem_classes="header"
            )
            
            with gr.Row():
                # Left side - Chat interface
                with gr.Column(scale=3):
                    chatbot_interface = gr.Chatbot(
                        label=t('chat.title'),
                        height=600,
                        show_label=True,
                        container=True,
                        bubble_full_width=False,
                        type="messages",  # Use new format
                        elem_classes="chat-container"
                    )
                    
                    with gr.Row():
                        msg_input = gr.Textbox(
                            label=t('chat.input_placeholder'),
                            placeholder=t('chat.input_placeholder'),
                            lines=2,
                            scale=4,
                            show_label=False
                        )
                        send_btn = gr.Button(t('chat.send_button'), variant="primary", scale=1)
                    
                    with gr.Row():
                        clear_btn = gr.Button(t('chat.clear_button'), variant="secondary")
                        reload_btn = gr.Button(t('chat.reload_button'), variant="secondary")
                
                # Right side - Settings and info
                with gr.Column(scale=1):
                    settings_md = gr.Markdown(f"### {t('settings.title')}")
                    
                    system_prompt = gr.Textbox(
                        label=t('settings.system_prompt.title'),
                        value=i18n.get_system_prompt_default(),
                        placeholder=i18n.get_system_prompt_default(),
                        lines=3
                    )
                    
                    temperature = gr.Slider(
                        label=t('settings.parameters.temperature.label'),
                        minimum=0.1,
                        maximum=2.0,
                        value=0.3,
                        step=0.1,
                        info=t('settings.parameters.temperature.info')
                    )
                    
                    max_tokens = gr.Slider(
                        label=t('settings.parameters.max_tokens.label'),
                        minimum=50,
                        maximum=1000,
                        value=512,
                        step=50,
                        info=t('settings.parameters.max_tokens.info')
                    )
                    
                    min_p = gr.Slider(
                        label=t('settings.parameters.min_p.label'),
                        minimum=0.01,
                        maximum=0.5,
                        value=0.15,
                        step=0.01,
                        info=t('settings.parameters.min_p.info')
                    )
                    
                    repetition_penalty = gr.Slider(
                        label=t('settings.parameters.repetition_penalty.label'),
                        minimum=1.0,
                        maximum=1.5,
                        value=1.05,
                        step=0.05,
                        info=t('settings.parameters.repetition_penalty.info')
                    )
                    
                    # Model information
                    model_info_md = gr.Markdown(
                        f"""
                        ### {t('model_info.title')}
                        - {t('model_info.model')}
                        - {t('model_info.parameters')}
                        - {t('model_info.architecture')}
                        - {t('model_info.context')}
                        - {t('model_info.precision')}
                        - {t('model_info.languages')}
                        """,
                        elem_classes="model-info"
                    )
                    
                    # Help section
                    help_md = gr.Markdown(
                        f"""
                        ### {t('help.title')}
                        - {t('help.deployment_guide')}
                        - {t('help.examples')}
                        - {t('help.github')}
                        - {t('help.model_card')}
                        """
                    )
            
            # Example questions - create after interface is built
            examples_component = None
            
            # Store components for updates
            self.components = {
                'language_selector': language_selector,
                'header_md': header_md,
                'chatbot_interface': chatbot_interface,
                'msg_input': msg_input,
                'send_btn': send_btn,
                'clear_btn': clear_btn,
                'reload_btn': reload_btn,
                'settings_md': settings_md,
                'system_prompt': system_prompt,
                'temperature': temperature,
                'max_tokens': max_tokens,
                'min_p': min_p,
                'repetition_penalty': repetition_penalty,
                'model_info_md': model_info_md,
                'help_md': help_md,
                'notification': notification
            }
            
            # Event handlers
            
            # Language change
            language_selector.change(
                self.change_language,
                inputs=[language_selector],
                outputs=[
                    header_md, chatbot_interface, msg_input, send_btn, 
                    clear_btn, reload_btn, settings_md, system_prompt,
                    temperature, max_tokens, min_p, repetition_penalty,
                    model_info_md, help_md, notification
                ]
            ).then(
                lambda: gr.update(visible=False),
                outputs=[notification]
            )
            
            # Chat functionality
            def send_message(message, history, temp, max_tok, min_p_val, rep_penalty, sys_prompt):
                return self.chatbot.chat(message, history, temp, max_tok, min_p_val, rep_penalty, sys_prompt)
            
            # Send button click
            send_btn.click(
                send_message,
                inputs=[msg_input, chatbot_interface, temperature, max_tokens, min_p, repetition_penalty, system_prompt],
                outputs=[chatbot_interface, msg_input]
            )
            
            # Enter to send
            msg_input.submit(
                send_message,
                inputs=[msg_input, chatbot_interface, temperature, max_tokens, min_p, repetition_penalty, system_prompt],
                outputs=[chatbot_interface, msg_input]
            )
            
            # Clear history
            clear_btn.click(
                self.chatbot.clear_history,
                outputs=[chatbot_interface]
            )
            
            # Reload model
            def reload_model():
                result = self.chatbot.load_model()
                return gr.update(value=result, visible=True)
            
            reload_btn.click(
                reload_model,
                outputs=[notification]
            ).then(
                lambda: gr.update(visible=False),
                outputs=[notification]
            )
        
        self.demo = demo
    
    def launch(self, **kwargs):
        """Launch the interface"""
        print(f"🚀 {t('app.title')} - {t('status.ready')}")
        print(f"📡 Language: {i18n.get_language_info()['native']} ({i18n.get_language_info()['name']})")
        print("📡 Access the interface at: http://localhost:7860")
        
        default_kwargs = {
            "server_name": "127.0.0.1",
            "server_port": 7860,
            "share": False,
            "show_api": False,
            "quiet": False
        }
        default_kwargs.update(kwargs)
        
        return self.demo.launch(**default_kwargs)

def main():
    """Main entry point for the application"""
    interface = MultilingualChatInterface()
    interface.launch()

if __name__ == "__main__":
    main()