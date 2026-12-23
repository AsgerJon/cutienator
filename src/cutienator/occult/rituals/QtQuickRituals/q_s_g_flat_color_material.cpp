//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgflatcolormaterial.h, Qt 6.12.0. Edited by hand on 2026-12-22
//  (the ledger's P215): the Cute++ class tells Python of its end.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgflatcolormaterial.h>
#include <QtGui/qcolor.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEnd(const void *object);

//  A QSGFlatColorMaterial that Python can take functions over in. Every QSGFlatColorMaterial
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQSGFlatColorMaterialCall0)(const void *, int *);
typedef void * (*CuteQSGFlatColorMaterialCall1)(const void *, int, int *);
typedef int (*CuteQSGFlatColorMaterialCall2)(const void *, const QSGMaterial *, int *);
class CuteQSGFlatColorMaterial : public QSGFlatColorMaterial {
public:
  using QSGFlatColorMaterial::QSGFlatColorMaterial;
  void *taken[3] = {};
  ~CuteQSGFlatColorMaterial() override { cuteSceneEnd(this); }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QSGMaterial4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QSGMaterial12createShaderEN20QSGRendererInterface10RenderModeE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QSGMaterial7compareEPKS_")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  QSGMaterialType *QSGFlatColorMaterial::type() const
  QSGMaterialType *type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGFlatColorMaterialCall0 cuteCall = reinterpret_cast<CuteQSGFlatColorMaterialCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGMaterialType *>(cuteGiven);
    }
    return QSGFlatColorMaterial::type();
  }

  //  QSGMaterialShader
  //      *QSGFlatColorMaterial::createShader(QSGRendererInterface::RenderM
  //      ode renderMode) const
  QSGMaterialShader *createShader(
      QSGRendererInterface::RenderMode renderMode) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGFlatColorMaterialCall1 cuteCall = reinterpret_cast<CuteQSGFlatColorMaterialCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, static_cast<int>(renderMode), &cuteHandled);
      if (cuteHandled) return static_cast<QSGMaterialShader *>(cuteGiven);
    }
    return QSGFlatColorMaterial::createShader(renderMode);
  }

  //  int QSGFlatColorMaterial::compare(const QSGMaterial *other) const
  int compare(const QSGMaterial *other) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGFlatColorMaterialCall2 cuteCall = reinterpret_cast<CuteQSGFlatColorMaterialCall2>(taken[2]);
      int cuteGiven = cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGFlatColorMaterial::compare(other);
  }
};

//  QSGFlatColorMaterial::QSGFlatColorMaterial()
extern "C" Q_DECL_EXPORT
QSGFlatColorMaterial *ritual_ZN20QSGFlatColorMaterialC1Ev() {
  return new CuteQSGFlatColorMaterial();
}

//  QSGMaterialType *QSGFlatColorMaterial::type() const
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_ZNK20QSGFlatColorMaterial4typeEv(
    const QSGFlatColorMaterial *self) {
  return self->type();
}

//  QSGMaterialShader
//      *QSGFlatColorMaterial::createShader(QSGRendererInterface::RenderMode
//      renderMode) const
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_ZNK20QSGFlatColorMaterial12createShaderEN20QSGRendererInterface10RenderModeE(
    const QSGFlatColorMaterial *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->createShader(renderMode);
}

//  void QSGFlatColorMaterial::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSGFlatColorMaterial8setColorERK6QColor(
    QSGFlatColorMaterial *self,
    const QColor *color) {
  self->setColor(*color);
}

//  const QColor &QSGFlatColorMaterial::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK20QSGFlatColorMaterial5colorEv(
    const QSGFlatColorMaterial *self) {
  return new QColor(self->color());
}

//  int QSGFlatColorMaterial::compare(const QSGMaterial *other) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QSGFlatColorMaterial7compareEPK11QSGMaterial(
    const QSGFlatColorMaterial *self,
    const QSGMaterial *other) {
  return self->compare(other);
}

//  a Python function taken by a CuteQSGFlatColorMaterial, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGFlatColorMaterial(
    QSGFlatColorMaterial *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGFlatColorMaterial *>(self)->take(key, call);
}

//  the QMetaType of QSGFlatColorMaterial, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGFlatColorMaterial() {
  return new QMetaType(QMetaType::fromType<QSGFlatColorMaterial>());
}

//  QSGMaterialType *QSGFlatColorMaterial::type() const
extern "C" Q_DECL_EXPORT
QSGMaterialType *ritual_own_ZNK20QSGFlatColorMaterial4typeEv(
    const QSGFlatColorMaterial *self) {
  return self->QSGFlatColorMaterial::type();
}

//  QSGMaterialShader
//      *QSGFlatColorMaterial::createShader(QSGRendererInterface::RenderMode
//      renderMode) const
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_own_ZNK20QSGFlatColorMaterial12createShaderEN20QSGRendererInterface10RenderModeE(
    const QSGFlatColorMaterial *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->QSGFlatColorMaterial::createShader(renderMode);
}

//  int QSGFlatColorMaterial::compare(const QSGMaterial *other) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QSGFlatColorMaterial7compareEPK11QSGMaterial(
    const QSGFlatColorMaterial *self,
    const QSGMaterial *other) {
  return self->QSGFlatColorMaterial::compare(other);
}
