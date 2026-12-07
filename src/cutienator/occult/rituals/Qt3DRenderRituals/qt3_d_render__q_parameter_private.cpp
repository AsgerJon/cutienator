//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qparameter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qparameter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>

//  A Qt3DRender::QParameterPrivate that Python can take functions over in. Every Qt3DRender::QParameterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QParameterPrivateCall0)(const void *, const QVariant *, int *);
typedef void (*CuteQt3DRender_QParameterPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QParameterPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QParameterPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QParameterPrivate : public Qt3DRender::QParameterPrivate {
public:
  using Qt3DRender::QParameterPrivate::QParameterPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender17QParameterPrivate8setValueERK8QVariant")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DRender::QParameterPrivate::setValue(const QVariant &v)
  void setValue(const QVariant &v) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QParameterPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QParameterPrivateCall0>(taken[0]);
      call(this, &v, &handled);
      if (handled) return;
    }
    Qt3DRender::QParameterPrivate::setValue(v);
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QParameterPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QParameterPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QParameterPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QParameterPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QParameterPrivateCall3 call = reinterpret_cast<CuteQt3DRender_QParameterPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QParameterPrivate::QParameterPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameterPrivate *ritual_ZN10Qt3DRender17QParameterPrivateC1Ev() {
  return new CuteQt3DRender_QParameterPrivate();
}

//  QParameter *Qt3DRender::QParameterPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_ZN10Qt3DRender17QParameterPrivate6q_funcEv(
    Qt3DRender::QParameterPrivate *self) {
  return self->q_func();
}

//  const QParameter *Qt3DRender::QParameterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QParameter *ritual_ZNK10Qt3DRender17QParameterPrivate6q_funcEv(
    const Qt3DRender::QParameterPrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QParameterPrivate::setValue(const QVariant &v)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QParameterPrivate8setValueERK8QVariant(
    Qt3DRender::QParameterPrivate *self,
    const QVariant *v) {
  self->setValue(*v);
}

//  a Python function taken by a CuteQt3DRender_QParameterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QParameterPrivate(
    Qt3DRender::QParameterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QParameterPrivate *>(self)->take(key, call);
}

//  void Qt3DRender::QParameterPrivate::setValue(const QVariant &v)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender17QParameterPrivate8setValueERK8QVariant(
    Qt3DRender::QParameterPrivate *self,
    const QVariant *v) {
  self->Qt3DRender::QParameterPrivate::setValue(*v);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString Qt3DRender::QParameterPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender17QParameterPrivate6m_name(
    Qt3DRender::QParameterPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DRender::QParameterPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QParameterPrivate6m_name(
    Qt3DRender::QParameterPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QVariant Qt3DRender::QParameterPrivate::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender17QParameterPrivate7m_value(
    Qt3DRender::QParameterPrivate *self) {
  return &self->m_value;
}

//  writes the data member QVariant Qt3DRender::QParameterPrivate::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QParameterPrivate7m_value(
    Qt3DRender::QParameterPrivate *self,
    const QVariant *value) {
  self->m_value = *value;
}

//  reads the data member QVariant
//      Qt3DRender::QParameterPrivate::m_backendValue
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_10Qt3DRender17QParameterPrivate14m_backendValue(
    Qt3DRender::QParameterPrivate *self) {
  return &self->m_backendValue;
}

//  writes the data member QVariant
//      Qt3DRender::QParameterPrivate::m_backendValue
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QParameterPrivate14m_backendValue(
    Qt3DRender::QParameterPrivate *self,
    const QVariant *value) {
  self->m_backendValue = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QParameterPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QParameterPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QParameterPrivate>());
}
