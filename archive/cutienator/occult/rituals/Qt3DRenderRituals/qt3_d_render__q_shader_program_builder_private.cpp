//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshaderprogrambuilder_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderprogrambuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>

//  A Qt3DRender::QShaderProgramBuilderPrivate that Python can take functions over in. Every Qt3DRender::QShaderProgramBuilderPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QShaderProgramBuilderPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QShaderProgramBuilderPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QShaderProgramBuilderPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QShaderProgramBuilderPrivate : public Qt3DRender::QShaderProgramBuilderPrivate {
public:
  using Qt3DRender::QShaderProgramBuilderPrivate::QShaderProgramBuilderPrivate;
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
      CuteQt3DRender_QShaderProgramBuilderPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QShaderProgramBuilderPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QShaderProgramBuilderPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QShaderProgramBuilderPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QShaderProgramBuilderPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QShaderProgramBuilderPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QShaderProgramBuilderPrivate::QShaderProgramBuilderPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilderPrivate *ritual_ZN10Qt3DRender28QShaderProgramBuilderPrivateC1Ev() {
  return new CuteQt3DRender_QShaderProgramBuilderPrivate();
}

//  QShaderProgramBuilder *Qt3DRender::QShaderProgramBuilderPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_ZN10Qt3DRender28QShaderProgramBuilderPrivate6q_funcEv(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return self->q_func();
}

//  const QShaderProgramBuilder
//      *Qt3DRender::QShaderProgramBuilderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QShaderProgramBuilder *ritual_ZNK10Qt3DRender28QShaderProgramBuilderPrivate6q_funcEv(
    const Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QShaderProgramBuilderPrivate::setShaderCode(const
//      QByteArray &code, QShaderProgram::ShaderType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender28QShaderProgramBuilderPrivate13setShaderCodeERK10QByteArrayNS_14QShaderProgram10ShaderTypeE(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *code,
    Qt3DRender::QShaderProgram::ShaderType type) {
  self->setShaderCode(*code, type);
}

//  a Python function taken by a CuteQt3DRender_QShaderProgramBuilderPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QShaderProgramBuilderPrivate(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QShaderProgramBuilderPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qlist.h>

//  reads the data member QShaderProgram *
//      Qt3DRender::QShaderProgramBuilderPrivate::m_shaderProgram
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate15m_shaderProgram(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return self->m_shaderProgram;
}

//  writes the data member QShaderProgram *
//      Qt3DRender::QShaderProgramBuilderPrivate::m_shaderProgram
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate15m_shaderProgram(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_shaderProgram = value;
}

//  reads the data member QStringList
//      Qt3DRender::QShaderProgramBuilderPrivate::m_enabledLayers
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate15m_enabledLayers(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_enabledLayers;
}

//  writes the data member QStringList
//      Qt3DRender::QShaderProgramBuilderPrivate::m_enabledLayers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate15m_enabledLayers(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QList<QString> *value) {
  self->m_enabledLayers = *value;
}

//  reads the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderGraph
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate19m_vertexShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_vertexShaderGraph;
}

//  writes the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate19m_vertexShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QUrl *value) {
  self->m_vertexShaderGraph = *value;
}

//  reads the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderGraph
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate24m_tessControlShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_tessControlShaderGraph;
}

//  writes the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate24m_tessControlShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QUrl *value) {
  self->m_tessControlShaderGraph = *value;
}

//  reads the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderGraph
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate21m_tessEvalShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_tessEvalShaderGraph;
}

//  writes the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate21m_tessEvalShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QUrl *value) {
  self->m_tessEvalShaderGraph = *value;
}

//  reads the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderGraph
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate21m_geometryShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_geometryShaderGraph;
}

//  writes the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate21m_geometryShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QUrl *value) {
  self->m_geometryShaderGraph = *value;
}

//  reads the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderGraph
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate21m_fragmentShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_fragmentShaderGraph;
}

//  writes the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate21m_fragmentShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QUrl *value) {
  self->m_fragmentShaderGraph = *value;
}

//  reads the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderGraph
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_computeShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_computeShaderGraph;
}

//  writes the data member QUrl
//      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderGraph
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_computeShaderGraph(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QUrl *value) {
  self->m_computeShaderGraph = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate18m_vertexShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_vertexShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_vertexShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate18m_vertexShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *value) {
  self->m_vertexShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate23m_tessControlShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_tessControlShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessControlShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate23m_tessControlShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *value) {
  self->m_tessControlShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_tessEvalShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_tessEvalShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_tessEvalShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_tessEvalShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *value) {
  self->m_tessEvalShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_geometryShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_geometryShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_geometryShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_geometryShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *value) {
  self->m_geometryShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate20m_fragmentShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_fragmentShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_fragmentShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate20m_fragmentShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *value) {
  self->m_fragmentShaderCode = *value;
}

//  reads the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderCode
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_10Qt3DRender28QShaderProgramBuilderPrivate19m_computeShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self) {
  return &self->m_computeShaderCode;
}

//  writes the data member QByteArray
//      Qt3DRender::QShaderProgramBuilderPrivate::m_computeShaderCode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender28QShaderProgramBuilderPrivate19m_computeShaderCode(
    Qt3DRender::QShaderProgramBuilderPrivate *self,
    const QByteArray *value) {
  self->m_computeShaderCode = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderProgramBuilderPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderProgramBuilderPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderProgramBuilderPrivate>());
}
