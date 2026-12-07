//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlvaluefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlvaluefilter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlValueFilterPrivate that Python can take functions over in. Every QQmlValueFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlValueFilterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlValueFilterPrivate : public QQmlValueFilterPrivate {
public:
  using QQmlValueFilterPrivate::QQmlValueFilterPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlValueFilterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlValueFilterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlValueFilter *QQmlValueFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlValueFilter *ritual_ZN22QQmlValueFilterPrivate6q_funcEv(
    QQmlValueFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlValueFilter *QQmlValueFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlValueFilter *ritual_ZNK22QQmlValueFilterPrivate6q_funcEv(
    const QQmlValueFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qvariant.h>

//  QQmlValueFilterPrivate::QQmlValueFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlValueFilterPrivate *ritual_ZN22QQmlValueFilterPrivateC1Ev() {
  return new CuteQQmlValueFilterPrivate();
}

//  reads the data member QVariant QQmlValueFilterPrivate::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlValueFilterPrivate7m_value(
    QQmlValueFilterPrivate *self) {
  return &self->m_value;
}

//  writes the data member QVariant QQmlValueFilterPrivate::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlValueFilterPrivate7m_value(
    QQmlValueFilterPrivate *self,
    const QVariant *value) {
  self->m_value = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlValueFilterPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlValueFilterPrivate(
    QQmlValueFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlValueFilterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlValueFilterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlValueFilterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlValueFilterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
