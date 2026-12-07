//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrangefilter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlrangefilter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlRangeFilterPrivate that Python can take functions over in. Every QQmlRangeFilterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlRangeFilterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlRangeFilterPrivate : public QQmlRangeFilterPrivate {
public:
  using QQmlRangeFilterPrivate::QQmlRangeFilterPrivate;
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
      CuteQQmlRangeFilterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlRangeFilterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlRangeFilter *QQmlRangeFilterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlRangeFilter *ritual_ZN22QQmlRangeFilterPrivate6q_funcEv(
    QQmlRangeFilterPrivate *self) {
  return self->q_func();
}

//  const QQmlRangeFilter *QQmlRangeFilterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlRangeFilter *ritual_ZNK22QQmlRangeFilterPrivate6q_funcEv(
    const QQmlRangeFilterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qvariant.h>

//  QQmlRangeFilterPrivate::QQmlRangeFilterPrivate()
extern "C" Q_DECL_EXPORT
QQmlRangeFilterPrivate *ritual_ZN22QQmlRangeFilterPrivateC1Ev() {
  return new CuteQQmlRangeFilterPrivate();
}

//  reads the data member QVariant QQmlRangeFilterPrivate::m_minimum
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlRangeFilterPrivate9m_minimum(
    QQmlRangeFilterPrivate *self) {
  return &self->m_minimum;
}

//  writes the data member QVariant QQmlRangeFilterPrivate::m_minimum
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate9m_minimum(
    QQmlRangeFilterPrivate *self,
    const QVariant *value) {
  self->m_minimum = *value;
}

//  reads the data member QVariant QQmlRangeFilterPrivate::m_maximum
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQmlRangeFilterPrivate9m_maximum(
    QQmlRangeFilterPrivate *self) {
  return &self->m_maximum;
}

//  writes the data member QVariant QQmlRangeFilterPrivate::m_maximum
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate9m_maximum(
    QQmlRangeFilterPrivate *self,
    const QVariant *value) {
  self->m_maximum = *value;
}

//  reads the data member bool QQmlRangeFilterPrivate::m_minimumInclusive
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlRangeFilterPrivate18m_minimumInclusive(
    QQmlRangeFilterPrivate *self) {
  return self->m_minimumInclusive;
}

//  writes the data member bool QQmlRangeFilterPrivate::m_minimumInclusive
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate18m_minimumInclusive(
    QQmlRangeFilterPrivate *self,
    bool value) {
  self->m_minimumInclusive = value;
}

//  reads the data member bool QQmlRangeFilterPrivate::m_maximumInclusive
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQmlRangeFilterPrivate18m_maximumInclusive(
    QQmlRangeFilterPrivate *self) {
  return self->m_maximumInclusive;
}

//  writes the data member bool QQmlRangeFilterPrivate::m_maximumInclusive
extern "C" Q_DECL_EXPORT
void ritual_set_22QQmlRangeFilterPrivate18m_maximumInclusive(
    QQmlRangeFilterPrivate *self,
    bool value) {
  self->m_maximumInclusive = value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlRangeFilterPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlRangeFilterPrivate(
    QQmlRangeFilterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlRangeFilterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlRangeFilterPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlRangeFilterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlRangeFilterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
