//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquickanimation_p_p.h>
#include <QtQuick/private/qquickanimatorjob_p.h>
#include <QtQuick/private/qquickstatechangescript_p.h>
#include <QtQml/private/qqmlcontext_p.h>
#include <QtQml/qqmlpropertyvaluesource.h>
#include <QtQml/qqml.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlexpression.h>
#include <QtQml/private/qqmlstringconverters_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/private/qqmlmetatype_p.h>
#include <QtQml/private/qqmlvaluetype_p.h>
#include <QtQml/private/qqmlproperty_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>
#include <QtCore/qfile.h>
#include <QtQml/private/qparallelanimationgroupjob_p.h>
#include <QtQml/private/qsequentialanimationgroupjob_p.h>
#include <QtCore/qset.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 941, as _ZN25QQuickScriptActionPrivateC1Ev
inline QQuickScriptActionPrivate::QQuickScriptActionPrivate()
    : QQuickAbstractAnimationPrivate(), hasRunScriptScript(false), reversing(false){}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 1003, as _ZN25QQuickScriptActionPrivate7executeEv
inline void QQuickScriptActionPrivate::execute()
{
    Q_Q(QQuickScriptAction);
    if (hasRunScriptScript && reversing)
        return;

    QQmlScriptString scriptStr = hasRunScriptScript ? runScriptScript : script;

    if (!scriptStr.isEmpty()) {
        QQmlExpression expr(scriptStr);
        expr.evaluate();
        if (expr.hasError())
            qmlWarning(q) << expr.error();
    }
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 982, as _ZN25QQuickScriptActionPrivate12createActionEv
inline QAbstractAnimationAction* QQuickScriptActionPrivate::createAction()
{
    return new Proxy(this);
}

//  from ../qtdeclarative/src/quick/util/qquickanimation.cpp, line 987, as _ZNK25QQuickScriptActionPrivate11debugActionE6QDebugi
inline void QQuickScriptActionPrivate::debugAction(QDebug d, int indentLevel) const
{
    QQmlScriptString scriptStr = hasRunScriptScript ? runScriptScript : script;

    if (!scriptStr.isEmpty()) {
        QQmlExpression expr(scriptStr);

        QByteArray ind(indentLevel, u' ');
        QString exprStr = expr.expression();
        int endOfFirstLine = exprStr.indexOf(u'\n');
        d << "\n" << ind.constData() << QStringView{exprStr}.left(endOfFirstLine);
        if (endOfFirstLine != -1 && endOfFirstLine < exprStr.size())
            d << "...";
    }
}
//  -----------------------------------------------------------------------

//  A QQuickScriptActionPrivate that Python can take functions over in. Every QQuickScriptActionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickScriptActionPrivateCall0)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickScriptActionPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickScriptActionPrivateCall2)(const void *, QAbstractAnimationJob *, int, int, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickScriptActionPrivateCall3)(const void *, QAbstractAnimationJob *, int *);
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
typedef void (*CuteQQuickScriptActionPrivateCall4)(const void *, QAbstractAnimationJob *, int, int *);
#endif  // QT_CONFIG(qml_animation)
class CuteQQuickScriptActionPrivate : public QQuickScriptActionPrivate {
public:
  using QQuickScriptActionPrivate::QQuickScriptActionPrivate;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener17animationFinishedEP21QAbstractAnimationJob")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener21animationStateChangedEP21QAbstractAnimationJobNS0_5StateES2_")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentLoopChangedEP21QAbstractAnimationJob")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
#if QT_CONFIG(qml_animation)
    if (!std::strcmp(key, "_ZN27QAnimationJobChangeListener27animationCurrentTimeChangedEP21QAbstractAnimationJobi")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_animation)
    return false;
  }

#if QT_CONFIG(qml_animation)
  //  void QQuickAbstractAnimationPrivate::animationFinished(QAbstractAnima
  //      tionJob *a0)
  void animationFinished(QAbstractAnimationJob *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickScriptActionPrivateCall0 call = reinterpret_cast<CuteQQuickScriptActionPrivateCall0>(taken[0]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickAbstractAnimationPrivate::animationFinished(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickScriptActionPrivateCall1 call = reinterpret_cast<CuteQQuickScriptActionPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationStateChanged(QAbstractAnim
  //      ationJob *a0, QAbstractAnimationJob::State a1,
  //      QAbstractAnimationJob::State a2)
  void animationStateChanged(
      QAbstractAnimationJob *a0,
      QAbstractAnimationJob::State a1,
      QAbstractAnimationJob::State a2) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickScriptActionPrivateCall2 call = reinterpret_cast<CuteQQuickScriptActionPrivateCall2>(taken[2]);
      call(this, a0, static_cast<int>(a1), static_cast<int>(a2), &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationStateChanged(a0, a1, a2);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationCurrentLoopChanged(QAbstra
  //      ctAnimationJob *a0)
  void animationCurrentLoopChanged(QAbstractAnimationJob *a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickScriptActionPrivateCall3 call = reinterpret_cast<CuteQQuickScriptActionPrivateCall3>(taken[3]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentLoopChanged(a0);
  }
#endif  // QT_CONFIG(qml_animation)

#if QT_CONFIG(qml_animation)
  //  void QAnimationJobChangeListener::animationCurrentTimeChanged(QAbstra
  //      ctAnimationJob *a0, int a1)
  void animationCurrentTimeChanged(
      QAbstractAnimationJob *a0,
      int a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickScriptActionPrivateCall4 call = reinterpret_cast<CuteQQuickScriptActionPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QAnimationJobChangeListener::animationCurrentTimeChanged(a0, a1);
  }
#endif  // QT_CONFIG(qml_animation)
};

//  QQuickScriptAction *QQuickScriptActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickScriptAction *ritual_ZN25QQuickScriptActionPrivate6q_funcEv(
    QQuickScriptActionPrivate *self) {
  return self->q_func();
}

//  const QQuickScriptAction *QQuickScriptActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickScriptAction *ritual_ZNK25QQuickScriptActionPrivate6q_funcEv(
    const QQuickScriptActionPrivate *self) {
  return self->q_func();
}

//  QQuickScriptActionPrivate::QQuickScriptActionPrivate()
extern "C" Q_DECL_EXPORT
QQuickScriptActionPrivate *ritual_ZN25QQuickScriptActionPrivateC1Ev() {
  return new CuteQQuickScriptActionPrivate();
}

//  void QQuickScriptActionPrivate::execute()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickScriptActionPrivate7executeEv(
    QQuickScriptActionPrivate *self) {
  self->execute();
}

//  QAbstractAnimationAction *QQuickScriptActionPrivate::createAction()
extern "C" Q_DECL_EXPORT
QAbstractAnimationAction *ritual_ZN25QQuickScriptActionPrivate12createActionEv(
    QQuickScriptActionPrivate *self) {
  return self->createAction();
}

//  void QQuickScriptActionPrivate::debugAction(QDebug d, int indentLevel)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QQuickScriptActionPrivate11debugActionE6QDebugi(
    const QQuickScriptActionPrivate *self,
    const QDebug *d,
    int indentLevel) {
  self->debugAction(*d, indentLevel);
}

//  a Python function taken by a CuteQQuickScriptActionPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickScriptActionPrivate(
    QQuickScriptActionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickScriptActionPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/qqmlscriptstring.h>
#include <QtCore/qstring.h>

//  reads the data member QQmlScriptString QQuickScriptActionPrivate::script
extern "C" Q_DECL_EXPORT
QQmlScriptString *ritual_get_25QQuickScriptActionPrivate6script(
    QQuickScriptActionPrivate *self) {
  return &self->script;
}

//  writes the data member QQmlScriptString QQuickScriptActionPrivate::script
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickScriptActionPrivate6script(
    QQuickScriptActionPrivate *self,
    const QQmlScriptString *value) {
  self->script = *value;
}

//  reads the data member QString QQuickScriptActionPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_25QQuickScriptActionPrivate4name(
    QQuickScriptActionPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QQuickScriptActionPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickScriptActionPrivate4name(
    QQuickScriptActionPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member QQmlScriptString
//      QQuickScriptActionPrivate::runScriptScript
extern "C" Q_DECL_EXPORT
QQmlScriptString *ritual_get_25QQuickScriptActionPrivate15runScriptScript(
    QQuickScriptActionPrivate *self) {
  return &self->runScriptScript;
}

//  writes the data member QQmlScriptString
//      QQuickScriptActionPrivate::runScriptScript
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickScriptActionPrivate15runScriptScript(
    QQuickScriptActionPrivate *self,
    const QQmlScriptString *value) {
  self->runScriptScript = *value;
}

//  reads the data member bool QQuickScriptActionPrivate::hasRunScriptScript
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickScriptActionPrivate18hasRunScriptScript(
    QQuickScriptActionPrivate *self) {
  return self->hasRunScriptScript;
}

//  writes the data member bool QQuickScriptActionPrivate::hasRunScriptScript
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickScriptActionPrivate18hasRunScriptScript(
    QQuickScriptActionPrivate *self,
    bool value) {
  self->hasRunScriptScript = value;
}

//  reads the data member bool QQuickScriptActionPrivate::reversing
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickScriptActionPrivate9reversing(
    QQuickScriptActionPrivate *self) {
  return self->reversing;
}

//  writes the data member bool QQuickScriptActionPrivate::reversing
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickScriptActionPrivate9reversing(
    QQuickScriptActionPrivate *self,
    bool value) {
  self->reversing = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickScriptActionPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickScriptActionPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickScriptActionPrivate>());
}
