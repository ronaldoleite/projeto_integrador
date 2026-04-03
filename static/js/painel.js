function aplicarMascaraCpf(valor) {
    return valor.replace(/\D/g, '').replace(/(\d{3})(\d)/, '$1.$2').replace(/(\d{3})(\d)/, '$1.$2').replace(/(\d{3})(\d{1,2})$/, '$1-$2');
}

function aplicarMascaraCep(valor) {
    return valor.replace(/\D/g, '').replace(/(\d{5})(\d)/, '$1-$2').slice(0, 9);
}

function aplicarMascaraTelefone(valor) {
    const limpo = valor.replace(/\D/g, '').slice(0, 11);
    if (limpo.length <= 10) {
        return limpo.replace(/(\d{2})(\d)/, '($1) $2').replace(/(\d{4})(\d)/, '$1-$2');
    }
    return limpo.replace(/(\d{2})(\d)/, '($1) $2').replace(/(\d{5})(\d)/, '$1-$2');
}

async function carregarHorariosDisponiveis() {
    const campoMedico = document.querySelector('[name="medico"]');
    const campoData = document.querySelector('[name="data_consulta"]');
    const campoHorario = document.querySelector('[name="horario_consulta"]');
    const ajuda = document.querySelector('[data-horario-ajuda]');
    const wrapper = document.querySelector('[data-slots-wrapper]');
    if (!campoMedico || !campoData || !campoHorario || !ajuda || !wrapper) return;

    const medicoId = campoMedico.value;
    const data = campoData.value;
    wrapper.innerHTML = '';
    wrapper.hidden = true;

    if (!medicoId || !data) {
        ajuda.textContent = 'Escolha um médico e uma data para carregar os horários.';
        return;
    }

    ajuda.textContent = 'Carregando horários disponíveis...';

    try {
        const resposta = await fetch(`/api/medicos/${medicoId}/horarios/?data=${data}`, {
            headers: { 'X-Requested-With': 'XMLHttpRequest' }
        });
        const dados = await resposta.json();
        wrapper.innerHTML = '';

        if (!resposta.ok || !dados.horarios_disponiveis || dados.horarios_disponiveis.length === 0) {
            ajuda.textContent = dados.detail || 'Nenhum horário disponível para a seleção atual.';
            return;
        }

        dados.horarios_disponiveis.forEach((horario) => {
            const botao = document.createElement('button');
            botao.type = 'button';
            botao.className = 'slot-horario';
            botao.textContent = horario;
            if ((campoHorario.value || '').slice(0, 5) === horario) {
                botao.classList.add('ativo');
            }
            botao.addEventListener('click', () => {
                campoHorario.value = `${horario}:00`;
                wrapper.querySelectorAll('.slot-horario').forEach((item) => item.classList.remove('ativo'));
                botao.classList.add('ativo');
                ajuda.textContent = `Horário selecionado: ${horario}`;
            });
            wrapper.appendChild(botao);
        });

        wrapper.hidden = false;
        ajuda.textContent = 'Selecione um dos horários disponíveis abaixo ou digite manualmente.';
    } catch (erro) {
        console.error('Erro ao buscar horários disponíveis:', erro);
        ajuda.textContent = 'Não foi possível carregar os horários disponíveis agora.';
    }
}

document.addEventListener('DOMContentLoaded', function () {
    const campoCep = document.querySelector('input[name="cep"]');
    const campoCpf = document.querySelector('input[name="cpf"]');
    const telefoneCampos = document.querySelectorAll('input[name="telefone"]');
    const campoDataConsulta = document.querySelector('input[name="data_consulta"]');
    const campoMedico = document.querySelector('[name="medico"]');

    if (campoCep) {
        campoCep.addEventListener('input', function () { this.value = aplicarMascaraCep(this.value); });
        campoCep.addEventListener('blur', async function () {
            const cep = this.value.replace(/\D/g, '');
            if (cep.length !== 8) return;
            try {
                const resposta = await fetch(`https://viacep.com.br/ws/${cep}/json/`);
                const dados = await resposta.json();
                if (dados.erro) return;
                const setValue = (name, value) => {
                    const campo = document.querySelector(`[name="${name}"]`);
                    if (campo) campo.value = value || '';
                };
                setValue('rua', dados.logradouro);
                setValue('bairro', dados.bairro);
                setValue('cidade', dados.localidade);
                setValue('estado', dados.uf);
            } catch (erro) {
                console.error('Erro ao buscar CEP:', erro);
            }
        });
    }

    if (campoCpf) {
        campoCpf.addEventListener('input', function () { this.value = aplicarMascaraCpf(this.value).slice(0, 14); });
    }

    telefoneCampos.forEach((campo) => {
        campo.addEventListener('input', function () { this.value = aplicarMascaraTelefone(this.value); });
    });

    if (campoDataConsulta) {
        const hoje = new Date().toISOString().split('T')[0];
        campoDataConsulta.min = hoje;
        campoDataConsulta.addEventListener('change', carregarHorariosDisponiveis);
    }

    if (campoMedico) {
        campoMedico.addEventListener('change', carregarHorariosDisponiveis);
    }

    carregarHorariosDisponiveis();
});


document.addEventListener("DOMContentLoaded", function () {
    const botao = document.getElementById("alternarMenu");
    const sidebar = document.getElementById("barraLateral");
    if (botao && sidebar) {
        botao.addEventListener("click", () => {
            sidebar.classList.toggle("recolhida");
            botao.setAttribute("aria-expanded", String(!sidebar.classList.contains("recolhida")));
        });
    }
});
