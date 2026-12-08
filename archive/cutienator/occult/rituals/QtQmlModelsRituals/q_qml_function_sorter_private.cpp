//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmlfunctionsorter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlfunctionsorter_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#endif

//  A QQmlFunctionSorterPrivate that Python can take functions over in. Every QQmlFunctionSorterPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQmlFunctionSorterPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQmlFunctionSorterPrivate : public QQmlFunctionSorterPrivate {
public:
  using QQmlFunctionSorterPrivate::QQmlFunctionSorterPrivate;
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
      CuteQQmlFunctionSorterPrivateCall0 cuteCall = reinterpret_cast<CuteQQmlFunctionSorterPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQmlFunctionSorter *QQmlFunctionSorterPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQmlFunctionSorter *ritual_ZN25QQmlFunctionSorterPrivate6q_funcEv(
    QQmlFunctionSorterPrivate *self) {
  return self->q_func();
}

//  const QQmlFunctionSorter *QQmlFunctionSorterPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQmlFunctionSorter *ritual_ZNK25QQmlFunctionSorterPrivate6q_funcEv(
    const QQmlFunctionSorterPrivate *self) {
  return self->q_func();
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
#include <QtCore/qmetaobject.h>
#include <QtCore/qvariant.h>

//  QQmlFunctionSorterPrivate::QQmlFunctionSorterPrivate()
extern "C" Q_DECL_EXPORT
QQmlFunctionSorterPrivate *ritual_ZN25QQmlFunctionSorterPrivateC1Ev() {
  return new CuteQQmlFunctionSorterPrivate();
}

//  reads the data member QMetaMethod QQmlFunctionSorterPrivate::m_method
extern "C" Q_DECL_EXPORT
QMetaMethod *ritual_get_25QQmlFunctionSorterPrivate8m_method(
    QQmlFunctionSorterPrivate *self) {
  return &self->m_method;
}

//  writes the data member QMetaMethod QQmlFunctionSorterPrivate::m_method
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionSorterPrivate8m_method(
    QQmlFunctionSorterPrivate *self,
    const QMetaMethod *value) {
  self->m_method = *value;
}

//  reads the data member QVariant
//      QQmlFunctionSorterPrivate::m_lhsParameterData
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_25QQmlFunctionSorterPrivate18m_lhsParameterData(
    QQmlFunctionSorterPrivate *self) {
  return &self->m_lhsParameterData;
}

//  writes the data member QVariant
//      QQmlFunctionSorterPrivate::m_lhsParameterData
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionSorterPrivate18m_lhsParameterData(
    QQmlFunctionSorterPrivate *self,
    const QVariant *value) {
  self->m_lhsParameterData = *value;
}

//  reads the data member QVariant
//      QQmlFunctionSorterPrivate::m_rhsParameterData
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_25QQmlFunctionSorterPrivate18m_rhsParameterData(
    QQmlFunctionSorterPrivate *self) {
  return &self->m_rhsParameterData;
}

//  writes the data member QVariant
//      QQmlFunctionSorterPrivate::m_rhsParameterData
extern "C" Q_DECL_EXPORT
void ritual_set_25QQmlFunctionSorterPrivate18m_rhsParameterData(
    QQmlFunctionSorterPrivate *self,
    const QVariant *value) {
  self->m_rhsParameterData = *value;
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)

//  a Python function taken by a CuteQQmlFunctionSorterPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlFunctionSorterPrivate(
    QQmlFunctionSorterPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlFunctionSorterPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQmlFunctionSorterPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlFunctionSorterPrivate() {
  return new QMetaType(QMetaType::fromType<QQmlFunctionSorterPrivate>());
}

#endif  // QT_CONFIG(qml_sfpm_model) && QT_CONFIG(proxymodel)
