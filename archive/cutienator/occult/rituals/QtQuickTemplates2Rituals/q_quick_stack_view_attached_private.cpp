//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickstackview_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstackview_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickstackview_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#if QT_CONFIG(quick_viewtransitions)
#include <QtQuickTemplates2/private/qquickstacktransition_p_p.h>
#endif
#include <QtCore/qscopedvaluerollback.h>
#include <QtQml/qjsvalue.h>
#include <QtQml/qqmlengine.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmlcomponent.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qqmlengine_p.h>
#include <QtQuickTemplates2/private/qquickstackview_p_p.h>
#include <QtQuickTemplates2/private/qquickstackelement_p_p.h>
#if QT_CONFIG(quick_viewtransitions)
#include <QtQuickTemplates2/private/qquickstacktransition_p_p.h>
#endif
#include <QtCore/qscopedvaluerollback.h>
#include <QtQml/qqmlinfo.h>
#include <QtQml/qqmllist.h>
#include <QtQml/private/qv4qmlcontext_p.h>
#include <QtQml/private/qv4qobjectwrapper_p.h>
#include <QtQml/private/qv4variantobject_p.h>
#include <QtQml/private/qv4urlobject_p.h>
#include <QtQuick/private/qquickanimation_p.h>
#include <QtQuick/private/qquicktransition_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickstackview.cpp, line 1707, as _ZN30QQuickStackViewAttachedPrivate17itemParentChangedEP10QQuickItemS1_
inline void QQuickStackViewAttachedPrivate::itemParentChanged(QQuickItem *item, QQuickItem *parent)
{
    Q_Q(QQuickStackViewAttached);
    int oldIndex = element ? element->index : -1;
    QQuickStackView *oldView = element ? element->view : nullptr;
    QQuickStackView::Status oldStatus = element ? element->status : QQuickStackView::Inactive;

    QQuickStackView *newView = qobject_cast<QQuickStackView *>(parent);
    element = newView ? QQuickStackViewPrivate::get(newView)->findElement(item) : nullptr;

    int newIndex = element ? element->index : -1;
    QQuickStackView::Status newStatus = element ? element->status : QQuickStackView::Inactive;

    if (oldIndex != newIndex)
        emit q->indexChanged();
    if (oldView != newView)
        emit q->viewChanged();
    if (oldStatus != newStatus)
        emit q->statusChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickstackview_p.cpp, line 155, as _ZNK22QQuickStackViewPrivate11findElementEP10QQuickItem
inline QQuickStackElement *QQuickStackViewPrivate::findElement(QQuickItem *item) const
{
    if (item) {
        for (QQuickStackElement *e : std::as_const(elements)) {
            if (e->item == item)
                return e;
        }
    }
    return nullptr;
}
//  -----------------------------------------------------------------------

//  A QQuickStackViewAttachedPrivate that Python can take functions over in. Every QQuickStackViewAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickStackViewAttachedPrivateCall0)(const void *, QQuickItem *, QQuickItem *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickStackViewAttachedPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickStackViewAttachedPrivate : public QQuickStackViewAttachedPrivate {
public:
  using QQuickStackViewAttachedPrivate::QQuickStackViewAttachedPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN30QQuickStackViewAttachedPrivate17itemParentChangedEP10QQuickItemS1_")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickStackViewAttachedPrivate::itemParentChanged(QQuickItem
  //      *item, QQuickItem *parent)
  void itemParentChanged(QQuickItem *item, QQuickItem *parent) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickStackViewAttachedPrivateCall0 call = reinterpret_cast<CuteQQuickStackViewAttachedPrivateCall0>(taken[0]);
      call(this, item, parent, &handled);
      if (handled) return;
    }
    QQuickStackViewAttachedPrivate::itemParentChanged(item, parent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickStackViewAttachedPrivateCall1 call = reinterpret_cast<CuteQQuickStackViewAttachedPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickStackViewAttached *QQuickStackViewAttachedPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickStackViewAttached *ritual_ZN30QQuickStackViewAttachedPrivate6q_funcEv(
    QQuickStackViewAttachedPrivate *self) {
  return self->q_func();
}

//  const QQuickStackViewAttached *QQuickStackViewAttachedPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickStackViewAttached *ritual_ZNK30QQuickStackViewAttachedPrivate6q_funcEv(
    const QQuickStackViewAttachedPrivate *self) {
  return self->q_func();
}

//  QQuickStackViewAttachedPrivate
//      *QQuickStackViewAttachedPrivate::get(QQuickStackViewAttached
//      *attached)
extern "C" Q_DECL_EXPORT
QQuickStackViewAttachedPrivate *ritual_ZN30QQuickStackViewAttachedPrivate3getEP23QQuickStackViewAttached(
    QQuickStackViewAttached *attached) {
  return QQuickStackViewAttachedPrivate::get(attached);
}

//  void QQuickStackViewAttachedPrivate::itemParentChanged(QQuickItem *item,
//      QQuickItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QQuickStackViewAttachedPrivate17itemParentChangedEP10QQuickItemS1_(
    QQuickStackViewAttachedPrivate *self,
    QQuickItem *item,
    QQuickItem *parent) {
  self->itemParentChanged(item, parent);
}

//  a Python function taken by a CuteQQuickStackViewAttachedPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickStackViewAttachedPrivate(
    QQuickStackViewAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickStackViewAttachedPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QQuickStackViewAttachedPrivate::explicitVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_30QQuickStackViewAttachedPrivate15explicitVisible(
    QQuickStackViewAttachedPrivate *self) {
  return self->explicitVisible;
}

//  writes the data member bool
//      QQuickStackViewAttachedPrivate::explicitVisible
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickStackViewAttachedPrivate15explicitVisible(
    QQuickStackViewAttachedPrivate *self,
    bool value) {
  self->explicitVisible = value;
}

//  reads the data member QQuickStackElement *
//      QQuickStackViewAttachedPrivate::element
extern "C" Q_DECL_EXPORT
QQuickStackElement *ritual_get_30QQuickStackViewAttachedPrivate7element(
    QQuickStackViewAttachedPrivate *self) {
  return self->element;
}

//  writes the data member QQuickStackElement *
//      QQuickStackViewAttachedPrivate::element
extern "C" Q_DECL_EXPORT
void ritual_set_30QQuickStackViewAttachedPrivate7element(
    QQuickStackViewAttachedPrivate *self,
    QQuickStackElement *value) {
  self->element = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQuickStackViewAttachedPrivate::QQuickStackViewAttachedPrivate()
extern "C" Q_DECL_EXPORT
QQuickStackViewAttachedPrivate *ritual_ZN30QQuickStackViewAttachedPrivateC1Ev() {
  return new CuteQQuickStackViewAttachedPrivate();
}

//  void QQuickStackViewAttachedPrivate::itemParentChanged(QQuickItem *item,
//      QQuickItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN30QQuickStackViewAttachedPrivate17itemParentChangedEP10QQuickItemS1_(
    QQuickStackViewAttachedPrivate *self,
    QQuickItem *item,
    QQuickItem *parent) {
  self->QQuickStackViewAttachedPrivate::itemParentChanged(item, parent);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickStackViewAttachedPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickStackViewAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickStackViewAttachedPrivate>());
}
