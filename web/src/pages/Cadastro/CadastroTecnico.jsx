import { useState, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { FaEye, FaEyeSlash, FaFileUpload, FaCheckCircle, FaTrash } from "react-icons/fa";
import useAuthStore from "../../stores/authStore";
import api from "../../api/api";
import logo from "../../assets/images/Logo-AnalisaAI.png";
import "./Cadastrar.css";

const LIMITE_NOME = 100;
const LIMITE_INSTITUICAO = 120;
const LIMITE_TEXTO_CURTO = 80;
const LIMITE_QUALIFICACAO = 150;
const LIMITE_REGISTRO = 30;
const MIN_SENHA = 6;
const MAX_SENHA = 8;
const TAMANHO_MAX_DOC_MB = 5;
const TAMANHO_MAX_DOC_BYTES = TAMANHO_MAX_DOC_MB * 1024 * 1024;
const FORMATOS_DOC_PERMITIDOS = ["application/pdf", "image/jpeg", "image/jpg", "image/png"];
const LINK_TERMOS_TECNICO = "https://drive.google.com/file/d/1_sY07D5L1nddlLNlGnMKQFofRsytAyBf/view?usp=sharing";

const cursosDisponiveis = [
  "Técnico em Agropecuária",
  "Técnico em Agricultura",
  "Técnico em Agroindústria",
  "Técnico em Agroecologia",
  "Técnico em Florestas",
  "Técnico em Meio Ambiente",
  "Técnico em Zootecnia",
  "Agronomia",
  "Engenharia Agrícola",
  "Zootecnia",
  "Medicina Veterinária",
  "Ciências Biológicas",
  "Gestão Ambiental",
  "Outro",
];

const especialidadesDisponiveis = [
  "Agronomia",
  "Zootecnia",
  "Medicina Veterinária",
  "Engenharia Florestal",
  "Técnico em Agropecuária",
  "Botânica / Biologia",
  "Outra",
];

export default function CadastroTecnico() {
  const navigate = useNavigate();
  const { register, loading: storeLoading } = useAuthStore();
  const docInputRef = useRef(null);

  const [nome, setNome] = useState("");
  const [telefone, setTelefone] = useState("");
  const [tipoTecnico, setTipoTecnico] = useState("");
  const [isProfessor, setIsProfessor] = useState(false);

  const [instituicao, setInstituicao] = useState("");
  const [curso, setCurso] = useState("");
  const [outroCurso, setOutroCurso] = useState("");

  const [qualificacao, setQualificacao] = useState("");
  const [registroProfissional, setRegistroProfissional] = useState("");
  const [especialidade, setEspecialidade] = useState("");
  const [outraEspecialidade, setOutraEspecialidade] = useState("");

  const [documento, setDocumento] = useState(null);
  const [erroDocumentoArquivo, setErroDocumentoArquivo] = useState("");

  const [senha, setSenha] = useState("");
  const [confirmarSenha, setConfirmarSenha] = useState("");
  const [verSenha, setVerSenha] = useState(false);
  const [verConfirmarSenha, setVerConfirmarSenha] = useState(false);

  const [aceitouTermos, setAceitouTermos] = useState(false);
  const [erroGeral, setErroGeral] = useState("");
  const [carregandoLocal, setCarregandoLocal] = useState(false);
  const [tentouEnviar, setTentouEnviar] = useState(false);

  const [tocados, setTocados] = useState({
    nome: false,
    telefone: false,
    tipoTecnico: false,
    instituicao: false,
    curso: false,
    outroCurso: false,
    especialidade: false,
    outraEspecialidade: false,
    qualificacao: false,
    documento: false,
    senha: false,
    confirmarSenha: false,
    termos: false,
  });

  const apenasTexto = (valor, limite) => {
    return valor.replace(/[^A-Za-zÀ-ÖØ-öø-ÿ\s]/g, "").slice(0, limite);
  };

  const formatarTelefone = (valor) => {
    const nums = valor.replace(/\D/g, "").slice(0, 11);
    if (nums.length <= 2) return nums;
    if (nums.length <= 6) return `(${nums.slice(0, 2)}) ${nums.slice(2)}`;
    if (nums.length <= 10) {
      return `(${nums.slice(0, 2)}) ${nums.slice(2, 6)}-${nums.slice(6)}`;
    }
    return `(${nums.slice(0, 2)}) ${nums.slice(2, 7)}-${nums.slice(7)}`;
  };

  const formatarRegistro = (valor) => {
    return valor
      .toUpperCase()
      .replace(/[^A-Z0-9\-\/\s]/g, "")
      .slice(0, LIMITE_REGISTRO);
  };

  const formatarTamanhoArquivo = (bytes) => {
    if (!bytes) return "";
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
  };

  const digitosTelefone = telefone.replace(/\D/g, "");
  const telefoneValido = digitosTelefone.length >= 10 && digitosTelefone.length <= 11;

  const cursoFinal = curso === "Outro" ? outroCurso.trim() : curso.trim();
  const especialidadeFinal =
    especialidade === "Outra" ? outraEspecialidade.trim() : especialidade.trim();

  const erroNome = (() => {
    if (!nome.trim()) return "O nome é obrigatório.";
    if (nome.trim().length < 3) return "Digite pelo menos 3 caracteres.";
    if (nome.length > LIMITE_NOME) return `Máximo de ${LIMITE_NOME} caracteres.`;
    return "";
  })();

  const erroTelefone = (() => {
    if (!digitosTelefone) return "O telefone com DDD é obrigatório.";
    if (!telefoneValido) {
      return `Telefone incompleto (${digitosTelefone.length}/10 ou 11 dígitos com DDD).`;
    }
    return "";
  })();

  const erroTipoTecnico = !tipoTecnico ? "Selecione se você é estudante ou profissional." : "";

  const erroInstituicao = (() => {
    if (tipoTecnico === "estudante" && !instituicao.trim()) {
      return "Informe a instituição de ensino.";
    }
    if (tipoTecnico === "profissional" && isProfessor && !instituicao.trim()) {
      return "Informe a instituição onde você leciona.";
    }
    return "";
  })();

  const erroCurso =
    tipoTecnico === "estudante" && !curso ? "Selecione seu curso." : "";

  const erroOutroCurso =
    tipoTecnico === "estudante" && curso === "Outro" && !outroCurso.trim()
      ? "Informe o nome do seu curso."
      : "";

  const erroEspecialidade =
    tipoTecnico === "profissional" && !especialidade
      ? "Selecione sua especialidade."
      : "";

  const erroOutraEspecialidade =
    tipoTecnico === "profissional" &&
    especialidade === "Outra" &&
    !outraEspecialidade.trim()
      ? "Informe sua especialidade."
      : "";

  const erroQualificacao =
    tipoTecnico === "profissional" && !qualificacao.trim()
      ? "Descreva sua formação ou qualificação profissional."
      : "";

  const erroDocumento = (() => {
    if (!tipoTecnico) return "";
    if (erroDocumentoArquivo) return erroDocumentoArquivo;
    if (!documento) return "O envio do documento comprobatório é obrigatório.";
    return "";
  })();

  const erroSenha = (() => {
    if (!senha) return "A senha é obrigatória.";
    if (senha.length < MIN_SENHA) {
      return `Mínimo de ${MIN_SENHA} caracteres (faltam ${MIN_SENHA - senha.length}).`;
    }
    if (senha.length > MAX_SENHA) {
      return `Máximo de ${MAX_SENHA} caracteres.`;
    }
    return "";
  })();

  const erroConfirmarSenha = (() => {
    if (!confirmarSenha) return "Confirme sua senha.";
    if (senha !== confirmarSenha) return "As senhas não coincidem.";
    return "";
  })();

  const marcarTocado = (campo) => {
    setTocados((prev) => ({ ...prev, [campo]: true }));
  };

  const exibirErroGeral = (mensagem) => {
    setErroGeral(mensagem);
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  const limparErroGeral = () => {
    if (erroGeral) setErroGeral("");
  };

  const aoSelecionarDocumento = (e) => {
    const arquivo = e.target.files?.[0];
    marcarTocado("documento");
    limparErroGeral();

    if (!arquivo) {
      return;
    }

    const extensaoValida = /\.(pdf|jpg|jpeg|png)$/i.test(arquivo.name);
    const mimeValido = FORMATOS_DOC_PERMITIDOS.includes(arquivo.type);

    if (!mimeValido && !extensaoValida) {
      setDocumento(null);
      setErroDocumentoArquivo("Formato inválido. Envie um arquivo PDF, JPG, JPEG ou PNG.");
      e.target.value = "";
      return;
    }

    if (arquivo.size > TAMANHO_MAX_DOC_BYTES) {
      setDocumento(null);
      setErroDocumentoArquivo(`O arquivo excede o tamanho máximo permitido de ${TAMANHO_MAX_DOC_MB} MB.`);
      e.target.value = "";
      return;
    }

    setErroDocumentoArquivo("");
    setDocumento(arquivo);
  };

  const removerDocumento = () => {
    setDocumento(null);
    setErroDocumentoArquivo("");
    marcarTocado("documento");
    if (docInputRef.current) {
      docInputRef.current.value = "";
    }
  };

  const finalizar = async (e) => {
    e.preventDefault();
    setErroGeral("");
    setTentouEnviar(true);
    setTocados({
      nome: true,
      telefone: true,
      tipoTecnico: true,
      instituicao: true,
      curso: true,
      outroCurso: true,
      especialidade: true,
      outraEspecialidade: true,
      qualificacao: true,
      documento: true,
      senha: true,
      confirmarSenha: true,
      termos: true,
    });

    const temErroCampo =
      erroNome ||
      erroTelefone ||
      erroTipoTecnico ||
      erroInstituicao ||
      erroCurso ||
      erroOutroCurso ||
      erroEspecialidade ||
      erroOutraEspecialidade ||
      erroQualificacao ||
      erroDocumento ||
      erroSenha ||
      erroConfirmarSenha;

    if (temErroCampo) {
      exibirErroGeral("Corrija os campos destacados em vermelho antes de continuar.");
      return;
    }

    if (!aceitouTermos) {
      exibirErroGeral("Você precisa aceitar os termos de uso para continuar.");
      return;
    }

    setCarregandoLocal(true);

    try {
      const formData = new FormData();
      formData.append("name", nome.trim());
      formData.append("phone", digitosTelefone);
      formData.append("password", senha);
      formData.append("confirm_password", confirmarSenha);
      formData.append("accept_terms", String(aceitouTermos));

      formData.append("role", "tecnico");
      formData.append("technician_type", tipoTecnico);
      formData.append(
        "is_professor",
        String(tipoTecnico === "profissional" && isProfessor)
      );

      if (instituicao.trim()) {
        formData.append("institution", instituicao.trim());
      }
      if (tipoTecnico === "estudante" && cursoFinal) {
        formData.append("course", cursoFinal);
      }
      if (qualificacao.trim()) {
        formData.append("qualification_description", qualificacao.trim());
      }
      if (registroProfissional.trim()) {
        formData.append("professional_register", registroProfissional.trim());
      }
      if (tipoTecnico === "profissional" && especialidadeFinal) {
        formData.append("specialty", especialidadeFinal);
      }

      // Campo obrigatório exigido pelo backend (POST /api/users/ multipart/form-data)
      formData.append("document", documento);

      if (typeof register === "function") {
        await register(formData);
      } else {
        await api.post("users/", formData);
      }

      navigate("/");
    } catch (err) {
      console.error("Erro ao cadastrar técnico:", err);
      setCarregandoLocal(false);

      if (!err?.response) {
        exibirErroGeral("Sem conexão com o servidor. Verifique sua internet.");
        return;
      }

      const status = err.response.status;
      const dadosErro = err.response.data;
      const storeErrorMsg = useAuthStore.getState().error;

      if (status === 409) {
        exibirErroGeral("Este telefone já está cadastrado no sistema.");
      } else if (dadosErro && typeof dadosErro === "object") {
        const primeiraMensagem =
          dadosErro.document?.[0] ||
          dadosErro.message ||
          dadosErro.detail ||
          Object.values(dadosErro).flat()[0];

        exibirErroGeral(
          typeof primeiraMensagem === "string"
            ? primeiraMensagem
            : storeErrorMsg || "Não foi possível realizar o cadastro."
        );
      } else {
        exibirErroGeral(
          storeErrorMsg || "Não foi possível realizar o cadastro. Tente novamente."
        );
      }
    }
  };

  const isProcessing = carregandoLocal || storeLoading;

  if (isProcessing) {
    return (
      <div
        style={{
          position: "fixed",
          top: 0,
          left: 0,
          width: "100vw",
          height: "100vh",
          backgroundColor: "#032b1d",
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          justifyContent: "center",
          color: "#fff",
          zIndex: 99999,
        }}
      >
        <img
          src={logo}
          alt="Logo AnalisaAI"
          style={{ height: "48px", marginBottom: "16px" }}
        />
        <p style={{ fontSize: "18px", fontFamily: "Montserrat, sans-serif" }}>
          Aguarde. Realizando cadastro...
        </p>
      </div>
    );
  }

  return (
    <div className="cadastro-container">
      <h3>Cadastro de Técnico</h3>

      <button
        className="voltar"
        type="button"
        onClick={() => navigate("/OpcoesCadastro")}
      >
        Voltar
      </button>

      {erroGeral && (
        <div className="cadastro-erro-banner">
          <span className="cadastro-erro-icon">!</span>
          <p>{erroGeral}</p>
        </div>
      )}

      <form onSubmit={finalizar} noValidate>
        <h4>Informações Pessoais</h4>

        <div className="campo">
          <label htmlFor="tec-nome">Nome *</label>
          <input
            id="tec-nome"
            type="text"
            maxLength={LIMITE_NOME}
            className={(tocados.nome || tentouEnviar) && erroNome ? "input-invalido" : ""}
            placeholder="Digite seu nome completo"
            value={nome}
            onBlur={() => marcarTocado("nome")}
            onChange={(e) => {
              setNome(apenasTexto(e.target.value, LIMITE_NOME));
              limparErroGeral();
            }}
          />
          {(tocados.nome || tentouEnviar) && erroNome && (
            <span className="texto-erro-campo">{erroNome}</span>
          )}
        </div>

        <div className="campo">
          <label htmlFor="tec-telefone">Telefone com DDD *</label>
          <input
            id="tec-telefone"
            type="tel"
            maxLength={15}
            className={(tocados.telefone || tentouEnviar) && erroTelefone ? "input-invalido" : ""}
            placeholder="Ex.: (88) 99999-9999"
            value={telefone}
            onBlur={() => marcarTocado("telefone")}
            onChange={(e) => {
              setTelefone(formatarTelefone(e.target.value));
              limparErroGeral();
            }}
          />
          {(tocados.telefone || tentouEnviar) && erroTelefone && (
            <span className="texto-erro-campo">{erroTelefone}</span>
          )}
        </div>

        <h4>Perfil Técnico</h4>

        <div className="campo">
          <label htmlFor="tec-perfil">Qual é o seu perfil? *</label>
          <select
            id="tec-perfil"
            className={(tocados.tipoTecnico || tentouEnviar) && erroTipoTecnico ? "input-invalido" : ""}
            value={tipoTecnico}
            onBlur={() => marcarTocado("tipoTecnico")}
            onChange={(e) => {
              setTipoTecnico(e.target.value);
              setIsProfessor(false);
              setInstituicao("");
              setCurso("");
              setOutroCurso("");
              setQualificacao("");
              setRegistroProfissional("");
              setEspecialidade("");
              setOutraEspecialidade("");
              limparErroGeral();
            }}
          >
            <option value="">Selecione seu perfil</option>
            <option value="estudante">Estudante</option>
            <option value="profissional">Profissional</option>
          </select>
          {(tocados.tipoTecnico || tentouEnviar) && erroTipoTecnico && (
            <span className="texto-erro-campo">{erroTipoTecnico}</span>
          )}
        </div>

        {tipoTecnico === "estudante" && (
          <>
            <div className="campo">
              <label htmlFor="tec-instituicao-est">Instituição de Ensino *</label>
              <input
                id="tec-instituicao-est"
                type="text"
                maxLength={LIMITE_INSTITUICAO}
                className={(tocados.instituicao || tentouEnviar) && erroInstituicao ? "input-invalido" : ""}
                placeholder="Ex.: Instituto Federal do Ceará"
                value={instituicao}
                onBlur={() => marcarTocado("instituicao")}
                onChange={(e) => {
                  setInstituicao(apenasTexto(e.target.value, LIMITE_INSTITUICAO));
                  limparErroGeral();
                }}
              />
              {(tocados.instituicao || tentouEnviar) && erroInstituicao && (
                <span className="texto-erro-campo">{erroInstituicao}</span>
              )}
            </div>

            <div className="campo">
              <label htmlFor="tec-curso">Curso *</label>
              <select
                id="tec-curso"
                className={(tocados.curso || tentouEnviar) && erroCurso ? "input-invalido" : ""}
                value={curso}
                onBlur={() => marcarTocado("curso")}
                onChange={(e) => {
                  setCurso(e.target.value);
                  setOutroCurso("");
                  limparErroGeral();
                }}
              >
                <option value="">Selecione seu curso</option>
                {cursosDisponiveis.map((item) => (
                  <option key={item} value={item}>
                    {item === "Outro" ? "Outro curso" : item}
                  </option>
                ))}
              </select>
              {(tocados.curso || tentouEnviar) && erroCurso && (
                <span className="texto-erro-campo">{erroCurso}</span>
              )}
            </div>

            {curso === "Outro" && (
              <div className="campo">
                <label htmlFor="tec-outro-curso">Informe seu curso *</label>
                <input
                  id="tec-outro-curso"
                  type="text"
                  maxLength={LIMITE_TEXTO_CURTO}
                  className={(tocados.outroCurso || tentouEnviar) && erroOutroCurso ? "input-invalido" : ""}
                  placeholder="Digite o nome do seu curso"
                  value={outroCurso}
                  onBlur={() => marcarTocado("outroCurso")}
                  onChange={(e) => {
                    setOutroCurso(apenasTexto(e.target.value, LIMITE_TEXTO_CURTO));
                    limparErroGeral();
                  }}
                />
                {(tocados.outroCurso || tentouEnviar) && erroOutroCurso && (
                  <span className="texto-erro-campo">{erroOutroCurso}</span>
                )}
              </div>
            )}
          </>
        )}

        {tipoTecnico === "profissional" && (
          <>
            <div className="campo-termos" style={{ marginBottom: "16px" }}>
              <label className="label-termos">
                <input
                  type="checkbox"
                  checked={isProfessor}
                  onChange={(e) => {
                    setIsProfessor(e.target.checked);
                    if (!e.target.checked) {
                      setInstituicao("");
                    }
                    limparErroGeral();
                  }}
                />
                <span>Também atuo como <strong>professor(a)</strong> na área.</span>
              </label>
            </div>

            {isProfessor && (
              <div className="campo">
                <label htmlFor="tec-instituicao-prof">Instituição onde leciona *</label>
                <input
                  id="tec-instituicao-prof"
                  type="text"
                  maxLength={LIMITE_INSTITUICAO}
                  className={(tocados.instituicao || tentouEnviar) && erroInstituicao ? "input-invalido" : ""}
                  placeholder="Informe sua instituição de ensino"
                  value={instituicao}
                  onBlur={() => marcarTocado("instituicao")}
                  onChange={(e) => {
                    setInstituicao(apenasTexto(e.target.value, LIMITE_INSTITUICAO));
                    limparErroGeral();
                  }}
                />
                {(tocados.instituicao || tentouEnviar) && erroInstituicao && (
                  <span className="texto-erro-campo">{erroInstituicao}</span>
                )}
              </div>
            )}

            <div className="campo">
              <label htmlFor="tec-especialidade">Especialidade *</label>
              <select
                id="tec-especialidade"
                className={(tocados.especialidade || tentouEnviar) && erroEspecialidade ? "input-invalido" : ""}
                value={especialidade}
                onBlur={() => marcarTocado("especialidade")}
                onChange={(e) => {
                  setEspecialidade(e.target.value);
                  setOutraEspecialidade("");
                  limparErroGeral();
                }}
              >
                <option value="">Selecione uma especialidade</option>
                {especialidadesDisponiveis.map((item) => (
                  <option key={item} value={item}>
                    {item}
                  </option>
                ))}
              </select>
              {(tocados.especialidade || tentouEnviar) && erroEspecialidade && (
                <span className="texto-erro-campo">{erroEspecialidade}</span>
              )}
            </div>

            {especialidade === "Outra" && (
              <div className="campo">
                <label htmlFor="tec-outra-esp">Informe sua especialidade *</label>
                <input
                  id="tec-outra-esp"
                  type="text"
                  maxLength={LIMITE_TEXTO_CURTO}
                  className={(tocados.outraEspecialidade || tentouEnviar) && erroOutraEspecialidade ? "input-invalido" : ""}
                  placeholder="Digite sua especialidade"
                  value={outraEspecialidade}
                  onBlur={() => marcarTocado("outraEspecialidade")}
                  onChange={(e) => {
                    setOutraEspecialidade(apenasTexto(e.target.value, LIMITE_TEXTO_CURTO));
                    limparErroGeral();
                  }}
                />
                {(tocados.outraEspecialidade || tentouEnviar) && erroOutraEspecialidade && (
                  <span className="texto-erro-campo">{erroOutraEspecialidade}</span>
                )}
              </div>
            )}

            <div className="campo">
              <label htmlFor="tec-qualificacao">Formação ou Qualificação Profissional *</label>
              <input
                id="tec-qualificacao"
                type="text"
                maxLength={LIMITE_QUALIFICACAO}
                className={(tocados.qualificacao || tentouEnviar) && erroQualificacao ? "input-invalido" : ""}
                placeholder="Descreva sua formação e qualificação"
                value={qualificacao}
                onBlur={() => marcarTocado("qualificacao")}
                onChange={(e) => {
                  setQualificacao(apenasTexto(e.target.value, LIMITE_QUALIFICACAO));
                  limparErroGeral();
                }}
              />
              {(tocados.qualificacao || tentouEnviar) && erroQualificacao && (
                <span className="texto-erro-campo">{erroQualificacao}</span>
              )}
            </div>

            <div className="campo">
              <label htmlFor="tec-registro">Registro Profissional (quando aplicável)</label>
              <input
                id="tec-registro"
                type="text"
                maxLength={LIMITE_REGISTRO}
                placeholder="CREA, CFTA, CRMV etc."
                value={registroProfissional}
                onChange={(e) => {
                  setRegistroProfissional(formatarRegistro(e.target.value));
                  limparErroGeral();
                }}
              />
            </div>
          </>
        )}

        {/* ==================== DOCUMENTO COMPROBATÓRIO (OBRIGATÓRIO) ==================== */}
        {tipoTecnico && (
          <div className="campo">
            <label htmlFor="tec-documento">Documento Comprobatório *</label>
            <small
              style={{
                display: "block",
                marginBottom: "8px",
                color: "#d1fae5",
                fontSize: "12.5px",
                lineHeight: "1.4",
              }}
            >
              {tipoTecnico === "estudante"
                ? "Anexe seu comprovante de matrícula ou declaração escolar atualizada (PDF, JPG, JPEG ou PNG — máx. 5 MB)."
                : isProfessor
                ? "Anexe seu diploma, carteira de registro profissional ou declaração de vínculo docente (PDF, JPG, JPEG ou PNG — máx. 5 MB)."
                : "Anexe seu diploma, certificado técnico ou carteira do conselho profissional (PDF, JPG, JPEG ou PNG — máx. 5 MB)."}
            </small>

            <input
              ref={docInputRef}
              id="tec-documento"
              type="file"
              accept=".pdf,.jpg,.jpeg,.png,application/pdf,image/jpeg,image/png"
              style={{ display: "none" }}
              onChange={aoSelecionarDocumento}
            />

            {!documento ? (
              <label
                htmlFor="tec-documento"
                className={(tocados.documento || tentouEnviar) && erroDocumento ? "input-invalido" : ""}
                style={{
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  gap: "10px",
                  padding: "14px 16px",
                  borderRadius: "10px",
                  border:
                    (tocados.documento || tentouEnviar) && erroDocumento
                      ? "1.5px dashed #ff6b6b"
                      : "1.5px dashed #10b981",
                  backgroundColor: "rgba(255, 255, 255, 0.08)",
                  color: "#ffffff",
                  cursor: "pointer",
                  fontWeight: "600",
                  fontSize: "14px",
                  textAlign: "center",
                }}
              >
                <FaFileUpload size={18} />
                <span>Selecionar documento (PDF, JPG, JPEG ou PNG)</span>
              </label>
            ) : (
              <div
                style={{
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "space-between",
                  gap: "10px",
                  padding: "12px 14px",
                  borderRadius: "10px",
                  border: "1.5px solid #10b981",
                  backgroundColor: "rgba(16, 185, 129, 0.16)",
                  color: "#ffffff",
                }}
              >
                <div style={{ display: "flex", alignItems: "center", gap: "10px", overflow: "hidden" }}>
                  <FaCheckCircle size={18} color="#34d399" style={{ flexShrink: 0 }} />
                  <div style={{ overflow: "hidden" }}>
                    <div
                      style={{
                        fontSize: "13.5px",
                        fontWeight: "600",
                        whiteSpace: "nowrap",
                        overflow: "hidden",
                        textOverflow: "ellipsis",
                      }}
                    >
                      {documento.name}
                    </div>
                    <div style={{ fontSize: "11.5px", color: "#a7f3d0" }}>
                      {formatarTamanhoArquivo(documento.size)} • Pronto para envio
                    </div>
                  </div>
                </div>

                <div style={{ display: "flex", alignItems: "center", gap: "8px", flexShrink: 0 }}>
                  <label
                    htmlFor="tec-documento"
                    style={{
                      cursor: "pointer",
                      fontSize: "12px",
                      fontWeight: "600",
                      padding: "6px 10px",
                      borderRadius: "6px",
                      backgroundColor: "rgba(255,255,255,0.15)",
                      color: "#fff",
                      margin: 0,
                    }}
                  >
                    Trocar
                  </label>
                  <button
                    type="button"
                    onClick={removerDocumento}
                    title="Remover arquivo"
                    style={{
                      background: "rgba(239, 68, 68, 0.25)",
                      border: "1px solid rgba(239, 68, 68, 0.5)",
                      color: "#fca5a5",
                      borderRadius: "6px",
                      padding: "6px 8px",
                      cursor: "pointer",
                      display: "flex",
                      alignItems: "center",
                    }}
                  >
                    <FaTrash size={13} />
                  </button>
                </div>
              </div>
            )}

            {(tocados.documento || tentouEnviar) && erroDocumento && (
              <span className="texto-erro-campo" style={{ marginTop: "6px" }}>
                {erroDocumento}
              </span>
            )}
          </div>
        )}

        <h4>Segurança</h4>

        <div className="campo">
          <label htmlFor="tec-senha">Senha *</label>
          <div className="input-senha-wrapper">
            <input
              id="tec-senha"
              type={verSenha ? "text" : "password"}
              maxLength={MAX_SENHA}
              className={(tocados.senha || tentouEnviar) && erroSenha ? "input-invalido" : ""}
              placeholder={`De ${MIN_SENHA} a ${MAX_SENHA} caracteres`}
              value={senha}
              onBlur={() => marcarTocado("senha")}
              onChange={(e) => {
                setSenha(e.target.value.slice(0, MAX_SENHA));
                if (!tocados.senha) marcarTocado("senha");
                limparErroGeral();
              }}
            />
            <button
              type="button"
              className="btn-olho-cadastro"
              onClick={() => setVerSenha(!verSenha)}
              tabIndex={-1}
            >
              {verSenha ? <FaEyeSlash size={18} /> : <FaEye size={18} />}
            </button>
          </div>

          {senha.length > 0 && senha.length < MIN_SENHA && (
            <span className="texto-erro-campo">
              Mínimo de {MIN_SENHA} caracteres (faltam {MIN_SENHA - senha.length}).
            </span>
          )}
          {senha.length >= MIN_SENHA && senha.length <= MAX_SENHA && (
            <span className="texto-sucesso-campo">
              ✓ Senha válida ({senha.length}/{MAX_SENHA} caracteres).
            </span>
          )}
          {(tocados.senha || tentouEnviar) && senha.length === 0 && (
            <span className="texto-erro-campo">A senha é obrigatória.</span>
          )}
        </div>

        <div className="campo">
          <label htmlFor="tec-confirmar-senha">Confirmar Senha *</label>
          <div className="input-senha-wrapper">
            <input
              id="tec-confirmar-senha"
              type={verConfirmarSenha ? "text" : "password"}
              maxLength={MAX_SENHA}
              className={
                (tocados.confirmarSenha || tentouEnviar) && erroConfirmarSenha
                  ? "input-invalido"
                  : ""
              }
              placeholder="Repita a senha"
              value={confirmarSenha}
              onBlur={() => marcarTocado("confirmarSenha")}
              onChange={(e) => {
                setConfirmarSenha(e.target.value.slice(0, MAX_SENHA));
                if (!tocados.confirmarSenha) marcarTocado("confirmarSenha");
                limparErroGeral();
              }}
            />
            <button
              type="button"
              className="btn-olho-cadastro"
              onClick={() => setVerConfirmarSenha(!verConfirmarSenha)}
              tabIndex={-1}
            >
              {verConfirmarSenha ? <FaEyeSlash size={18} /> : <FaEye size={18} />}
            </button>
          </div>

          {confirmarSenha.length > 0 && senha !== confirmarSenha && (
            <span className="texto-erro-campo">As senhas não coincidem.</span>
          )}
          {confirmarSenha.length > 0 &&
            senha === confirmarSenha &&
            senha.length >= MIN_SENHA &&
            senha.length <= MAX_SENHA && (
              <span className="texto-sucesso-campo">✓ As senhas coincidem.</span>
            )}
          {(tocados.confirmarSenha || tentouEnviar) && confirmarSenha.length === 0 && (
            <span className="texto-erro-campo">Confirme sua senha.</span>
          )}
        </div>

        <div className="campo-termos">
          <label className="label-termos">
            <input
              type="checkbox"
              checked={aceitouTermos}
              onChange={(e) => {
                setAceitouTermos(e.target.checked);
                marcarTocado("termos");
                limparErroGeral();
              }}
            />
            <span>
              Li e aceito os{" "}
              <a
                href={LINK_TERMOS_TECNICO}
                target="_blank"
                rel="noopener noreferrer"
                onClick={(e) => e.stopPropagation()}
                style={{
                  color: "#0b6e4f",
                  fontWeight: "bold",
                  textDecoration: "underline",
                }}
              >
                termos de uso
              </a>{" "}
              e a política de privacidade (autorizando o compartilhamento das
              imagens com técnicos agrícolas para validação).
            </span>
          </label>
          {(tocados.termos || tentouEnviar) && !aceitouTermos && (
            <span className="texto-erro-campo" style={{ marginTop: "6px" }}>
              Você precisa aceitar os termos de uso para criar sua conta.
            </span>
          )}
        </div>

        <div className="campo-botao">
          <button type="submit" disabled={isProcessing}>
            {isProcessing ? "Cadastrando..." : "Cadastrar-se"}
          </button>
        </div>
      </form>
    </div>
  );
}