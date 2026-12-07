//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/shader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/shader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DRender::Render::Shader that Python can take functions over in. Every Qt3DRender::Render::Shader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Render_ShaderCall0)(const void *, const Qt3DCore::QNode *, bool, int *);
class CuteQt3DRender_Render_Shader : public Qt3DRender::Render::Shader {
public:
  using Qt3DRender::Render::Shader::Shader;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QBackendNode16syncFromFrontEndEPKNS_5QNodeEb")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Render::Shader::syncFromFrontEnd(const
  //      Qt3DCore::QNode *frontEnd, bool firstTime)
  void syncFromFrontEnd(
      const Qt3DCore::QNode *frontEnd,
      bool firstTime) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Render_ShaderCall0 call = reinterpret_cast<CuteQt3DRender_Render_ShaderCall0>(taken[0]);
      call(this, frontEnd, firstTime, &handled);
      if (handled) return;
    }
    Qt3DRender::Render::Shader::syncFromFrontEnd(frontEnd, firstTime);
  }
};

//  Qt3DRender::Render::Shader::Shader()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Shader *ritual_ZN10Qt3DRender6Render6ShaderC1Ev() {
  return new CuteQt3DRender_Render_Shader();
}

//  Qt3DRender::Render::Shader::~Shader()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6ShaderD1Ev(
    Qt3DRender::Render::Shader *self) {
  delete self;
}

//  void Qt3DRender::Render::Shader::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader7cleanupEv(
    Qt3DRender::Render::Shader *self) {
  self->cleanup();
}

//  const std::vector<QByteArray> &Qt3DRender::Render::Shader::shaderCode()
//      const
extern "C" Q_DECL_EXPORT
const std::vector<QByteArray> *ritual_ZNK10Qt3DRender6Render6Shader10shaderCodeEv(
    const Qt3DRender::Render::Shader *self) {
  return &(self->shaderCode());
}

//  void Qt3DRender::Render::Shader::setShaderCode(QShaderProgram::ShaderType
//      type, const QByteArray &code)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader13setShaderCodeENS_14QShaderProgram10ShaderTypeERK10QByteArray(
    Qt3DRender::Render::Shader *self,
    Qt3DRender::QShaderProgram::ShaderType type,
    const QByteArray *code) {
  self->setShaderCode(type, *code);
}

//  void Qt3DRender::Render::Shader::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Shader *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  QString Qt3DRender::Render::Shader::log() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender6Render6Shader3logEv(
    const Qt3DRender::Render::Shader *self) {
  return new QString(self->log());
}

//  QShaderProgram::Status Qt3DRender::Render::Shader::status() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::Status ritual_ZNK10Qt3DRender6Render6Shader6statusEv(
    const Qt3DRender::Render::Shader *self) {
  return self->status();
}

//  void Qt3DRender::Render::Shader::setFormat(QShaderProgram::Format format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader9setFormatENS_14QShaderProgram6FormatE(
    Qt3DRender::Render::Shader *self,
    Qt3DRender::QShaderProgram::Format format) {
  self->setFormat(format);
}

//  QShaderProgram::Format Qt3DRender::Render::Shader::format() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::Format ritual_ZNK10Qt3DRender6Render6Shader6formatEv(
    const Qt3DRender::Render::Shader *self) {
  return self->format();
}

//  bool Qt3DRender::Render::Shader::isDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render6Shader7isDirtyEv(
    const Qt3DRender::Render::Shader *self) {
  return self->isDirty();
}

//  void Qt3DRender::Render::Shader::unsetDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader10unsetDirtyEv(
    Qt3DRender::Render::Shader *self) {
  self->unsetDirty();
}

//  bool Qt3DRender::Render::Shader::requiresFrontendSync() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render6Shader20requiresFrontendSyncEv(
    const Qt3DRender::Render::Shader *self) {
  return self->requiresFrontendSync();
}

//  void Qt3DRender::Render::Shader::unsetRequiresFrontendSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader25unsetRequiresFrontendSyncEv(
    Qt3DRender::Render::Shader *self) {
  self->unsetRequiresFrontendSync();
}

//  void Qt3DRender::Render::Shader::setLog(const QString &log)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader6setLogERK7QString(
    Qt3DRender::Render::Shader *self,
    const QString *log) {
  self->setLog(*log);
}

//  void Qt3DRender::Render::Shader::setStatus(QShaderProgram::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader9setStatusENS_14QShaderProgram6StatusE(
    Qt3DRender::Render::Shader *self,
    Qt3DRender::QShaderProgram::Status status) {
  self->setStatus(status);
}

//  void Qt3DRender::Render::Shader::initializeFromReference(const Shader
//      &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader23initializeFromReferenceERKS1_(
    Qt3DRender::Render::Shader *self,
    const Qt3DRender::Render::Shader *other) {
  self->initializeFromReference(*other);
}

//  void Qt3DRender::Render::Shader::requestCacheRebuild()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render6Shader19requestCacheRebuildEv(
    Qt3DRender::Render::Shader *self) {
  self->requestCacheRebuild();
}

//  a Python function taken by a CuteQt3DRender_Render_Shader, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Render_Shader(
    Qt3DRender::Render::Shader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Render_Shader *>(self)->take(key, call);
}

//  void Qt3DRender::Render::Shader::syncFromFrontEnd(const Qt3DCore::QNode
//      *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render6Shader16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::Shader *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::Shader::syncFromFrontEnd(frontEnd, firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString Qt3DRender::Render::Shader::m_log
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render6Shader5m_log(
    Qt3DRender::Render::Shader *self) {
  return new QString(self->m_log);
}

//  writes the data member QString Qt3DRender::Render::Shader::m_log
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Shader5m_log(
    Qt3DRender::Render::Shader *self,
    const QString *value) {
  self->m_log = *value;
}

//  reads the data member bool
//      Qt3DRender::Render::Shader::m_requiresFrontendSync
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render6Shader22m_requiresFrontendSync(
    Qt3DRender::Render::Shader *self) {
  return self->m_requiresFrontendSync;
}

//  writes the data member bool
//      Qt3DRender::Render::Shader::m_requiresFrontendSync
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Shader22m_requiresFrontendSync(
    Qt3DRender::Render::Shader *self,
    bool value) {
  self->m_requiresFrontendSync = value;
}

//  reads the data member QShaderProgram::Status
//      Qt3DRender::Render::Shader::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::Status ritual_get_10Qt3DRender6Render6Shader8m_status(
    Qt3DRender::Render::Shader *self) {
  return self->m_status;
}

//  writes the data member QShaderProgram::Status
//      Qt3DRender::Render::Shader::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Shader8m_status(
    Qt3DRender::Render::Shader *self,
    Qt3DRender::QShaderProgram::Status value) {
  self->m_status = value;
}

//  reads the data member QShaderProgram::Format
//      Qt3DRender::Render::Shader::m_format
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::Format ritual_get_10Qt3DRender6Render6Shader8m_format(
    Qt3DRender::Render::Shader *self) {
  return self->m_format;
}

//  writes the data member QShaderProgram::Format
//      Qt3DRender::Render::Shader::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Shader8m_format(
    Qt3DRender::Render::Shader *self,
    Qt3DRender::QShaderProgram::Format value) {
  self->m_format = value;
}

//  reads the data member bool Qt3DRender::Render::Shader::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render6Shader7m_dirty(
    Qt3DRender::Render::Shader *self) {
  return self->m_dirty;
}

//  writes the data member bool Qt3DRender::Render::Shader::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render6Shader7m_dirty(
    Qt3DRender::Render::Shader *self,
    bool value) {
  self->m_dirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Shader, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Shader() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Shader>());
}
