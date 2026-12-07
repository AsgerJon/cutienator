//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshaderprogram_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderprogram_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A Qt3DRender::QShaderProgramPrivate that Python can take functions over in. Every Qt3DRender::QShaderProgramPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QShaderProgramPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QShaderProgramPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QShaderProgramPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QShaderProgramPrivate : public Qt3DRender::QShaderProgramPrivate {
public:
  using Qt3DRender::QShaderProgramPrivate::QShaderProgramPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QShaderProgramPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QShaderProgramPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QShaderProgramPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QShaderProgramPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QShaderProgramPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QShaderProgramPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QShaderProgramPrivate::QShaderProgramPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramPrivate *ritual_ZN10Qt3DRender21QShaderProgramPrivateC1Ev() {
  return new CuteQt3DRender_QShaderProgramPrivate();
}

//  QShaderProgram *Qt3DRender::QShaderProgramPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_ZN10Qt3DRender21QShaderProgramPrivate6q_funcEv(
    Qt3DRender::QShaderProgramPrivate *self) {
  return self->q_func();
}

//  const QShaderProgram *Qt3DRender::QShaderProgramPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QShaderProgram *ritual_ZNK10Qt3DRender21QShaderProgramPrivate6q_funcEv(
    const Qt3DRender::QShaderProgramPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QShaderProgramPrivate::setLog(const QString &log)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QShaderProgramPrivate6setLogERK7QString(
    Qt3DRender::QShaderProgramPrivate *self,
    const QString *log) {
  self->setLog(*log);
}

//  void Qt3DRender::QShaderProgramPrivate::setStatus(QShaderProgram::Status
//      status)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender21QShaderProgramPrivate9setStatusENS_14QShaderProgram6StatusE(
    Qt3DRender::QShaderProgramPrivate *self,
    Qt3DRender::QShaderProgram::Status status) {
  self->setStatus(status);
}

//  QByteArray Qt3DRender::QShaderProgramPrivate::deincludify(const
//      QByteArray &contents, const QString &filePath)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10Qt3DRender21QShaderProgramPrivate11deincludifyERK10QByteArrayRK7QString(
    const QByteArray *contents,
    const QString *filePath) {
  return new QByteArray(
      Qt3DRender::QShaderProgramPrivate::deincludify(
          *contents,
          *filePath));
}

//  QByteArray Qt3DRender::QShaderProgramPrivate::deincludify(const QString
//      &filePath)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10Qt3DRender21QShaderProgramPrivate11deincludifyERK7QString(
    const QString *filePath) {
  return new QByteArray(
      Qt3DRender::QShaderProgramPrivate::deincludify(
          *filePath));
}

//  QByteArray
//      Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(const
//      QByteArray &content, int &currentBinding, int &currentInputLocation,
//      int &currentOutputLocation)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10Qt3DRender21QShaderProgramPrivate25resolveAutoBindingIndicesERK10QByteArrayRiS4_S4_(
    const QByteArray *content,
    int *currentBinding,
    int *currentInputLocation,
    int *currentOutputLocation) {
  return new QByteArray(
      Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(
          *content,
          *currentBinding,
          *currentInputLocation,
          *currentOutputLocation));
}

//  QByteArray
//      Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(const
//      QByteArray &content)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN10Qt3DRender21QShaderProgramPrivate25resolveAutoBindingIndicesERK10QByteArray(
    const QByteArray *content) {
  return new QByteArray(
      Qt3DRender::QShaderProgramPrivate::resolveAutoBindingIndices(
          *content));
}

//  a Python function taken by a CuteQt3DRender_QShaderProgramPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QShaderProgramPrivate(
    Qt3DRender::QShaderProgramPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QShaderProgramPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_vertexShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender21QShaderProgramPrivate18m_vertexShaderCode(
    Qt3DRender::QShaderProgramPrivate *self) {
  return &self->m_vertexShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_vertexShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate18m_vertexShaderCode(
    Qt3DRender::QShaderProgramPrivate *self,
    const QByteArray *value) {
  self->m_vertexShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_tessControlShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender21QShaderProgramPrivate23m_tessControlShaderCode(
    Qt3DRender::QShaderProgramPrivate *self) {
  return &self->m_tessControlShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_tessControlShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate23m_tessControlShaderCode(
    Qt3DRender::QShaderProgramPrivate *self,
    const QByteArray *value) {
  self->m_tessControlShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_tessEvalShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender21QShaderProgramPrivate20m_tessEvalShaderCode(
    Qt3DRender::QShaderProgramPrivate *self) {
  return &self->m_tessEvalShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_tessEvalShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate20m_tessEvalShaderCode(
    Qt3DRender::QShaderProgramPrivate *self,
    const QByteArray *value) {
  self->m_tessEvalShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_geometryShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender21QShaderProgramPrivate20m_geometryShaderCode(
    Qt3DRender::QShaderProgramPrivate *self) {
  return &self->m_geometryShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_geometryShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate20m_geometryShaderCode(
    Qt3DRender::QShaderProgramPrivate *self,
    const QByteArray *value) {
  self->m_geometryShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_fragmentShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender21QShaderProgramPrivate20m_fragmentShaderCode(
    Qt3DRender::QShaderProgramPrivate *self) {
  return &self->m_fragmentShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_fragmentShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate20m_fragmentShaderCode(
    Qt3DRender::QShaderProgramPrivate *self,
    const QByteArray *value) {
  self->m_fragmentShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_computeShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender21QShaderProgramPrivate19m_computeShaderCode(
    Qt3DRender::QShaderProgramPrivate *self) {
  return &self->m_computeShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramPrivate::m_computeShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate19m_computeShaderCode(
    Qt3DRender::QShaderProgramPrivate *self,
    const QByteArray *value) {
  self->m_computeShaderCode = *value;
}

//  reads the data member QString Qt3DRender::QShaderProgramPrivate::m_log
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender21QShaderProgramPrivate5m_log(
    Qt3DRender::QShaderProgramPrivate *self) {
  return new QString(self->m_log);
}

//  writes the data member QString Qt3DRender::QShaderProgramPrivate::m_log
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate5m_log(
    Qt3DRender::QShaderProgramPrivate *self,
    const QString *value) {
  self->m_log = *value;
}

//  reads the data member QShaderProgram::Status
//      Qt3DRender::QShaderProgramPrivate::m_status
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::Status ritual_get_10Qt3DRender21QShaderProgramPrivate8m_status(
    Qt3DRender::QShaderProgramPrivate *self) {
  return self->m_status;
}

//  writes the data member QShaderProgram::Status
//      Qt3DRender::QShaderProgramPrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate8m_status(
    Qt3DRender::QShaderProgramPrivate *self,
    Qt3DRender::QShaderProgram::Status value) {
  self->m_status = value;
}

//  reads the data member QShaderProgram::Format
//      Qt3DRender::QShaderProgramPrivate::m_format
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram::Format ritual_get_10Qt3DRender21QShaderProgramPrivate8m_format(
    Qt3DRender::QShaderProgramPrivate *self) {
  return self->m_format;
}

//  writes the data member QShaderProgram::Format
//      Qt3DRender::QShaderProgramPrivate::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender21QShaderProgramPrivate8m_format(
    Qt3DRender::QShaderProgramPrivate *self,
    Qt3DRender::QShaderProgram::Format value) {
  self->m_format = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderProgramPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderProgramPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderProgramPrivate>());
}
