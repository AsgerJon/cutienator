//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickindicatorbutton_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickindicatorbutton_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickindicatorbutton_p.h>
#include <QtQuickTemplates2/private/qquickdeferredexecute_p_p.h>
#include <QtQuickTemplates2/private/qquickcontrol_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickindicatorbutton_p.cpp, line 12, as _ZN28QQuickIndicatorButtonPrivate15cancelIndicatorEv
inline void QQuickIndicatorButtonPrivate::cancelIndicator()
{
    Q_Q(QQuickIndicatorButton);
    quickCancelDeferred(q, indicatorName());
}

//  from ../qtdeclarative/src/quicktemplates/qquickindicatorbutton_p.cpp, line 18, as _ZN28QQuickIndicatorButtonPrivate16executeIndicatorEb
inline void QQuickIndicatorButtonPrivate::executeIndicator(bool complete)
{
    Q_Q(QQuickIndicatorButton);
    if (indicator.wasExecuted())
        return;

    if (!indicator || complete)
        quickBeginDeferred(q, indicatorName(), indicator);
    if (complete)
        quickCompleteDeferred(q, indicatorName(), indicator);
}
//  -----------------------------------------------------------------------

//  A QQuickIndicatorButtonPrivate that Python can take functions over in. Every QQuickIndicatorButtonPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickIndicatorButtonPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickIndicatorButtonPrivate : public QQuickIndicatorButtonPrivate {
public:
  using QQuickIndicatorButtonPrivate::QQuickIndicatorButtonPrivate;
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
      CuteQQuickIndicatorButtonPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickIndicatorButtonPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickIndicatorButton *QQuickIndicatorButtonPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickIndicatorButton *ritual_ZN28QQuickIndicatorButtonPrivate6q_funcEv(
    QQuickIndicatorButtonPrivate *self) {
  return self->q_func();
}

//  const QQuickIndicatorButton *QQuickIndicatorButtonPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickIndicatorButton *ritual_ZNK28QQuickIndicatorButtonPrivate6q_funcEv(
    const QQuickIndicatorButtonPrivate *self) {
  return self->q_func();
}

//  QQuickIndicatorButtonPrivate
//      *QQuickIndicatorButtonPrivate::get(QQuickIndicatorButton *button)
extern "C" Q_DECL_EXPORT
QQuickIndicatorButtonPrivate *ritual_ZN28QQuickIndicatorButtonPrivate3getEP21QQuickIndicatorButton(
    QQuickIndicatorButton *button) {
  return QQuickIndicatorButtonPrivate::get(button);
}

//  void QQuickIndicatorButtonPrivate::cancelIndicator()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickIndicatorButtonPrivate15cancelIndicatorEv(
    QQuickIndicatorButtonPrivate *self) {
  self->cancelIndicator();
}

//  void QQuickIndicatorButtonPrivate::executeIndicator(bool complete)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QQuickIndicatorButtonPrivate16executeIndicatorEb(
    QQuickIndicatorButtonPrivate *self,
    bool complete) {
  self->executeIndicator(complete);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickIndicatorButtonPrivate::QQuickIndicatorButtonPrivate()
extern "C" Q_DECL_EXPORT
QQuickIndicatorButtonPrivate *ritual_ZN28QQuickIndicatorButtonPrivateC1Ev() {
  return new CuteQQuickIndicatorButtonPrivate();
}

//  reads the data member bool QQuickIndicatorButtonPrivate::pressed
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQuickIndicatorButtonPrivate7pressed(
    QQuickIndicatorButtonPrivate *self) {
  return self->pressed;
}

//  writes the data member bool QQuickIndicatorButtonPrivate::pressed
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickIndicatorButtonPrivate7pressed(
    QQuickIndicatorButtonPrivate *self,
    bool value) {
  self->pressed = value;
}

//  reads the data member bool QQuickIndicatorButtonPrivate::hovered
extern "C" Q_DECL_EXPORT
bool ritual_get_28QQuickIndicatorButtonPrivate7hovered(
    QQuickIndicatorButtonPrivate *self) {
  return self->hovered;
}

//  writes the data member bool QQuickIndicatorButtonPrivate::hovered
extern "C" Q_DECL_EXPORT
void ritual_set_28QQuickIndicatorButtonPrivate7hovered(
    QQuickIndicatorButtonPrivate *self,
    bool value) {
  self->hovered = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickIndicatorButtonPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickIndicatorButtonPrivate(
    QQuickIndicatorButtonPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickIndicatorButtonPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickIndicatorButtonPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickIndicatorButtonPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickIndicatorButtonPrivate>());
}
