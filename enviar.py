import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_REMETENTE = os.environ["EMAIL_USER"]
SENHA_APP = os.environ["EMAIL_PASS"]


def criar_html(dados):
    linhas_tabela = ""
    campos = [
        ("Empresa", dados["empresa"]),
        ("CNPJ / CPF", dados["cnpj"]),
        ("Telefone", dados["telefone"]),
        ("Serviço", dados["servico"]),
    ]

    for rotulo, valor in campos:
        if valor:
            linhas_tabela += f"""
            <tr>
              <td style="padding: 8px; border: 1px solid #ddd;"><strong>{rotulo}:</strong></td>
              <td style="padding: 8px; border: 1px solid #ddd;">{valor}</td>
            </tr>
            """

    bloco_observacao = (
        f"<p>{dados['mensagem']}</p>" if dados["mensagem"] else ""
    )

    return f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #333; line-height: 1.6; max-width: 600px;">
        <h2>Olá, {dados['nome']}!</h2>
        <p>Seguem as informações referentes ao seu atendimento:</p>
        
        <table style="width: 100%; border-collapse: collapse; margin: 16px 0; background-color: #f9f9f9;">
          {linhas_tabela}
        </table>

        {bloco_observacao}

        <p>Qualquer dúvida, basta responder diretamente a este e-mail.</p>
        <br>
        <p>Atenciosamente,<br><strong>Sua Equipe</strong></p>
      </body>
    </html>
    """


def disparar():
    dados = {
        "nome": os.environ.get("CLIENTE_NOME", "").strip(),
        "email": os.environ.get("CLIENTE_EMAIL", "").strip(),
        "empresa": os.environ.get("CLIENTE_EMPRESA", "").strip(),
        "cnpj": os.environ.get("CLIENTE_CNPJ", "").strip(),
        "telefone": os.environ.get("CLIENTE_TELEFONE", "").strip(),
        "servico": os.environ.get("CLIENTE_SERVICO", "").strip(),
        "mensagem": os.environ.get("CLIENTE_MENSAGEM", "").strip(),
    }

    msg = MIMEMultipart("alternative")
    titulo_empresa = f" - {dados['empresa']}" if dados["empresa"] else ""
    msg["Subject"] = f"{dados['servico']}{titulo_empresa}"
    msg["From"] = EMAIL_REMETENTE
    msg["To"] = dados["email"]

    corpo_html = criar_html(dados)
    msg.attach(MIMEText(corpo_html, "html"))

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(EMAIL_REMETENTE, SENHA_APP)
    server.sendmail(EMAIL_REMETENTE, dados["email"], msg.as_string())
    server.quit()

    print(f"[SUCESSO] E-mail enviado para {dados['nome']} ({dados['email']})")


if __name__ == "__main__":
    disparar()
