//  Written by dev_tooling.RitualGenerator from the records of QtQuickDialogs
//  2QuickImpl/6.12.0/QtQuickDialogs2QuickImpl/private/qquickmessagedialogimp
//  l_p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickDialogs2QuickImpl/private/qtquickdialogs2quickimplglobal_p.h>
#include <QtQuickDialogs2QuickImpl/QtQuickDialogs2QuickImpl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickDialogs2QuickImpl/private/qquickmessagedialogimpl_p.h>
#include <QtQuickDialogs2QuickImpl/private/qquickmessagedialogimpl_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickMessageDialogImplAttachedPrivate that Python can take functions over in. Every QQuickMessageDialogImplAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickMessageDialogImplAttachedPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickMessageDialogImplAttachedPrivate : public QQuickMessageDialogImplAttachedPrivate {
public:
  using QQuickMessageDialogImplAttachedPrivate::QQuickMessageDialogImplAttachedPrivate;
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
      CuteQQuickMessageDialogImplAttachedPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickMessageDialogImplAttachedPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickMessageDialogImplAttached
//      *QQuickMessageDialogImplAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickMessageDialogImplAttached *ritual_ZN38QQuickMessageDialogImplAttachedPrivate6q_funcEv(
    QQuickMessageDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickMessageDialogImplAttached
//      *QQuickMessageDialogImplAttachedPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickMessageDialogImplAttached *ritual_ZNK38QQuickMessageDialogImplAttachedPrivate6q_funcEv(
    const QQuickMessageDialogImplAttachedPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickMessageDialogImplAttachedPrivate::QQuickMessageDialogImplAttachedPr
//      ivate()
extern "C" Q_DECL_EXPORT
QQuickMessageDialogImplAttachedPrivate *ritual_ZN38QQuickMessageDialogImplAttachedPrivateC1Ev() {
  return new CuteQQuickMessageDialogImplAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuickTemplates2/QtQuickTemplates2>
#include <QtQuickTemplates2/private/qquickbutton_p.h>

//  reads the data member QPointer<QQuickDialogButtonBox>
//      QQuickMessageDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
QQuickDialogButtonBox *ritual_get_38QQuickMessageDialogImplAttachedPrivate9buttonBox(
    QQuickMessageDialogImplAttachedPrivate *self) {
  return (self->buttonBox).data();
}

//  writes the data member QPointer<QQuickDialogButtonBox>
//      QQuickMessageDialogImplAttachedPrivate::buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_38QQuickMessageDialogImplAttachedPrivate9buttonBox(
    QQuickMessageDialogImplAttachedPrivate *self,
    QQuickDialogButtonBox *value) {
  self->buttonBox = QPointer<QQuickDialogButtonBox>(value);
}

//  reads the data member QPointer<QQuickButton>
//      QQuickMessageDialogImplAttachedPrivate::detailedTextButton
extern "C" Q_DECL_EXPORT
QQuickButton *ritual_get_38QQuickMessageDialogImplAttachedPrivate18detailedTextButton(
    QQuickMessageDialogImplAttachedPrivate *self) {
  return (self->detailedTextButton).data();
}

//  writes the data member QPointer<QQuickButton>
//      QQuickMessageDialogImplAttachedPrivate::detailedTextButton
extern "C" Q_DECL_EXPORT
void ritual_set_38QQuickMessageDialogImplAttachedPrivate18detailedTextButton(
    QQuickMessageDialogImplAttachedPrivate *self,
    QQuickButton *value) {
  self->detailedTextButton = QPointer<QQuickButton>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickMessageDialogImplAttachedPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickMessageDialogImplAttachedPrivate(
    QQuickMessageDialogImplAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickMessageDialogImplAttachedPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickMessageDialogImplAttachedPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickMessageDialogImplAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickMessageDialogImplAttachedPrivate>());
}
