//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/6.12.0/QtOpenGL/private/qopenglcustomshaderstage_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtOpenGL/QtOpenGL>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtOpenGL/private/qopenglcustomshaderstage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QOpenGLCustomShaderStage that Python can take functions over in. Every QOpenGLCustomShaderStage
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQOpenGLCustomShaderStageCall0)(const void *, QOpenGLShaderProgram *, int *);
class CuteQOpenGLCustomShaderStage : public QOpenGLCustomShaderStage {
public:
  using QOpenGLCustomShaderStage::QOpenGLCustomShaderStage;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24QOpenGLCustomShaderStage11setUniformsEP20QOpenGLShaderProgram")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QOpenGLCustomShaderStage::setUniforms(QOpenGLShaderProgram *a0)
  void setUniforms(QOpenGLShaderProgram *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQOpenGLCustomShaderStageCall0 call = reinterpret_cast<CuteQOpenGLCustomShaderStageCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QOpenGLCustomShaderStage::setUniforms(a0);
  }
};

//  QOpenGLCustomShaderStagePrivate *QOpenGLCustomShaderStage::d_func()
extern "C" Q_DECL_EXPORT
QOpenGLCustomShaderStagePrivate *ritual_ZN24QOpenGLCustomShaderStage6d_funcEv(
    QOpenGLCustomShaderStage *self) {
  return self->d_func();
}

//  const QOpenGLCustomShaderStagePrivate *QOpenGLCustomShaderStage::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QOpenGLCustomShaderStagePrivate *ritual_ZNK24QOpenGLCustomShaderStage6d_funcEv(
    const QOpenGLCustomShaderStage *self) {
  return self->d_func();
}

//  QOpenGLCustomShaderStage::QOpenGLCustomShaderStage()
extern "C" Q_DECL_EXPORT
QOpenGLCustomShaderStage *ritual_ZN24QOpenGLCustomShaderStageC1Ev() {
  return new CuteQOpenGLCustomShaderStage();
}

//  QOpenGLCustomShaderStage::~QOpenGLCustomShaderStage()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLCustomShaderStageD1Ev(
    QOpenGLCustomShaderStage *self) {
  delete self;
}

//  void QOpenGLCustomShaderStage::setUniforms(QOpenGLShaderProgram *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLCustomShaderStage11setUniformsEP20QOpenGLShaderProgram(
    QOpenGLCustomShaderStage *self,
    QOpenGLShaderProgram *a0) {
  self->setUniforms(a0);
}

//  void QOpenGLCustomShaderStage::setUniformsDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLCustomShaderStage16setUniformsDirtyEv(
    QOpenGLCustomShaderStage *self) {
  self->setUniformsDirty();
}

//  bool QOpenGLCustomShaderStage::setOnPainter(QPainter *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QOpenGLCustomShaderStage12setOnPainterEP8QPainter(
    QOpenGLCustomShaderStage *self,
    QPainter *a0) {
  return self->setOnPainter(a0);
}

//  void QOpenGLCustomShaderStage::removeFromPainter(QPainter *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLCustomShaderStage17removeFromPainterEP8QPainter(
    QOpenGLCustomShaderStage *self,
    QPainter *a0) {
  self->removeFromPainter(a0);
}

//  QByteArray QOpenGLCustomShaderStage::source() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK24QOpenGLCustomShaderStage6sourceEv(
    const QOpenGLCustomShaderStage *self) {
  return new QByteArray(self->source());
}

//  void QOpenGLCustomShaderStage::setInactive()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLCustomShaderStage11setInactiveEv(
    QOpenGLCustomShaderStage *self) {
  self->setInactive();
}

//  void QOpenGLCustomShaderStage::setSource(const QByteArray &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QOpenGLCustomShaderStage9setSourceERK10QByteArray(
    QOpenGLCustomShaderStage *self,
    const QByteArray *a0) {
  self->setSource(*a0);
}

//  a Python function taken by a CuteQOpenGLCustomShaderStage, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLCustomShaderStage(
    QOpenGLCustomShaderStage *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLCustomShaderStage *>(self)->take(key, call);
}

//  void QOpenGLCustomShaderStage::setUniforms(QOpenGLShaderProgram *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QOpenGLCustomShaderStage11setUniformsEP20QOpenGLShaderProgram(
    QOpenGLCustomShaderStage *self,
    QOpenGLShaderProgram *a0) {
  self->QOpenGLCustomShaderStage::setUniforms(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QOpenGLCustomShaderStagePrivate *
//      QOpenGLCustomShaderStage::d_ptr
extern "C" Q_DECL_EXPORT
QOpenGLCustomShaderStagePrivate *ritual_get_24QOpenGLCustomShaderStage5d_ptr(
    QOpenGLCustomShaderStage *self) {
  return self->d_ptr;
}

//  writes the data member QOpenGLCustomShaderStagePrivate *
//      QOpenGLCustomShaderStage::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_24QOpenGLCustomShaderStage5d_ptr(
    QOpenGLCustomShaderStage *self,
    QOpenGLCustomShaderStagePrivate *value) {
  self->d_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QOpenGLCustomShaderStage, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLCustomShaderStage() {
  return new QMetaType(QMetaType::fromType<QOpenGLCustomShaderStage>());
}
