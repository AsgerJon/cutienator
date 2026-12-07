//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickLayouts/private/qquicklayoutglobal_p.h>
#include <QtQuickLayouts/QtQuickLayouts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/private/qquicklayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/private/qquicklayout_p.h>
#include <QtCore/QEvent>
#include <QtCore/qcoreapplication.h>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/qstack.h>
#include <QtCore/qmath.h>
#include <QtQml/qqmlinfo.h>
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicklayouts/qquicklayout.cpp, line 777, as _ZNK19QQuickLayoutPrivate14applySizeHintsEv
inline void QQuickLayoutPrivate::applySizeHints() const
{
    Q_Q(const QQuickLayout);

    QQuickLayout *that = const_cast<QQuickLayout*>(q);
    QQuickLayoutAttached *info = attachedLayoutObject(that, true);

    const QSizeF min = q->sizeHint(Qt::MinimumSize);
    const QSizeF max = q->sizeHint(Qt::MaximumSize);
    const QSizeF pref = q->sizeHint(Qt::PreferredSize);
    info->setMinimumImplicitSize(min);
    info->setMaximumImplicitSize(max);
    that->setImplicitSize(pref.width(), pref.height());
}
//  -----------------------------------------------------------------------

//  A QQuickLayoutPrivate that Python can take functions over in. Every QQuickLayoutPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickLayoutPrivateCall0)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickLayoutPrivateCall1)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickLayoutPrivateCall2)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickLayoutPrivateCall3)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickLayoutPrivateCall4)(const void *, int, int *);
typedef qreal (*CuteQQuickLayoutPrivateCall5)(const void *, int *);
typedef qreal (*CuteQQuickLayoutPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickLayoutPrivateCall7)(const void *, int *);
typedef void (*CuteQQuickLayoutPrivateCall8)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickLayoutPrivateCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickLayoutPrivateCall10)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickLayoutPrivateCall11)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickLayoutPrivateCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickLayoutPrivateCall13)(const void *, bool, int *);
typedef void * (*CuteQQuickLayoutPrivateCall14)(const void *, int *);
typedef void (*CuteQQuickLayoutPrivateCall15)(const void *, int *);
typedef void (*CuteQQuickLayoutPrivateCall16)(const void *, int *);
typedef void (*CuteQQuickLayoutPrivateCall17)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickLayoutPrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickLayoutPrivate : public QQuickLayoutPrivate {
public:
  using QQuickLayoutPrivate::QQuickLayoutPrivate;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[8] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[11] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall0 call = reinterpret_cast<CuteQQuickLayoutPrivateCall0>(taken[0]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall1 call = reinterpret_cast<CuteQQuickLayoutPrivateCall1>(taken[1]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::removePointerHandler(h);
  }

  //  QtPrivate::QQuickAttachedPropertyPropagator
  //      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
  //      QMetaObject *attachedType)
  QtPrivate::QQuickAttachedPropertyPropagator *attachedPropertyPropagator_parent(
      const QMetaObject *attachedType) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall2 call = reinterpret_cast<CuteQQuickLayoutPrivateCall2>(taken[2]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall3 call = reinterpret_cast<CuteQQuickLayoutPrivateCall3>(taken[3]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall4 call = reinterpret_cast<CuteQQuickLayoutPrivateCall4>(taken[4]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall5 call = reinterpret_cast<CuteQQuickLayoutPrivateCall5>(taken[5]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall6 call = reinterpret_cast<CuteQQuickLayoutPrivateCall6>(taken[6]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall7 call = reinterpret_cast<CuteQQuickLayoutPrivateCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall8 call = reinterpret_cast<CuteQQuickLayoutPrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall9 call = reinterpret_cast<CuteQQuickLayoutPrivateCall9>(taken[9]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall10 call = reinterpret_cast<CuteQQuickLayoutPrivateCall10>(taken[10]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall11 call = reinterpret_cast<CuteQQuickLayoutPrivateCall11>(taken[11]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall12 call = reinterpret_cast<CuteQQuickLayoutPrivateCall12>(taken[12]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall13 call = reinterpret_cast<CuteQQuickLayoutPrivateCall13>(taken[13]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall14 call = reinterpret_cast<CuteQQuickLayoutPrivateCall14>(taken[14]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall15 call = reinterpret_cast<CuteQQuickLayoutPrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall16 call = reinterpret_cast<CuteQQuickLayoutPrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall17 call = reinterpret_cast<CuteQQuickLayoutPrivateCall17>(taken[17]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickLayoutPrivateCall18 call = reinterpret_cast<CuteQQuickLayoutPrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickLayout *QQuickLayoutPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickLayout *ritual_ZN19QQuickLayoutPrivate6q_funcEv(
    QQuickLayoutPrivate *self) {
  return self->q_func();
}

//  const QQuickLayout *QQuickLayoutPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickLayout *ritual_ZNK19QQuickLayoutPrivate6q_funcEv(
    const QQuickLayoutPrivate *self) {
  return self->q_func();
}

//  QQuickLayoutPrivate::QQuickLayoutPrivate()
extern "C" Q_DECL_EXPORT
QQuickLayoutPrivate *ritual_ZN19QQuickLayoutPrivateC1Ev() {
  return new CuteQQuickLayoutPrivate();
}

//  void QQuickLayoutPrivate::applySizeHints() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QQuickLayoutPrivate14applySizeHintsEv(
    const QQuickLayoutPrivate *self) {
  self->applySizeHints();
}

//  a Python function taken by a CuteQQuickLayoutPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickLayoutPrivate(
    QQuickLayoutPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickLayoutPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member unsigned int QQuickLayoutPrivate::m_dirty
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QQuickLayoutPrivate7m_dirty(
    QQuickLayoutPrivate *self) {
  return self->m_dirty;
}

//  writes the data member unsigned int QQuickLayoutPrivate::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickLayoutPrivate7m_dirty(
    QQuickLayoutPrivate *self,
    unsigned int value) {
  self->m_dirty = value;
}

//  reads the data member unsigned int
//      QQuickLayoutPrivate::m_dirtyArrangement
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QQuickLayoutPrivate18m_dirtyArrangement(
    QQuickLayoutPrivate *self) {
  return self->m_dirtyArrangement;
}

//  writes the data member unsigned int
//      QQuickLayoutPrivate::m_dirtyArrangement
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickLayoutPrivate18m_dirtyArrangement(
    QQuickLayoutPrivate *self,
    unsigned int value) {
  self->m_dirtyArrangement = value;
}

//  reads the data member unsigned int QQuickLayoutPrivate::m_isReady
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QQuickLayoutPrivate9m_isReady(
    QQuickLayoutPrivate *self) {
  return self->m_isReady;
}

//  writes the data member unsigned int QQuickLayoutPrivate::m_isReady
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickLayoutPrivate9m_isReady(
    QQuickLayoutPrivate *self,
    unsigned int value) {
  self->m_isReady = value;
}

//  reads the data member unsigned int
//      QQuickLayoutPrivate::m_disableRearrange
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QQuickLayoutPrivate18m_disableRearrange(
    QQuickLayoutPrivate *self) {
  return self->m_disableRearrange;
}

//  writes the data member unsigned int
//      QQuickLayoutPrivate::m_disableRearrange
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickLayoutPrivate18m_disableRearrange(
    QQuickLayoutPrivate *self,
    unsigned int value) {
  self->m_disableRearrange = value;
}

//  reads the data member unsigned int
//      QQuickLayoutPrivate::m_hasItemChangeListeners
extern "C" Q_DECL_EXPORT
unsigned int ritual_get_19QQuickLayoutPrivate24m_hasItemChangeListeners(
    QQuickLayoutPrivate *self) {
  return self->m_hasItemChangeListeners;
}

//  writes the data member unsigned int
//      QQuickLayoutPrivate::m_hasItemChangeListeners
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickLayoutPrivate24m_hasItemChangeListeners(
    QQuickLayoutPrivate *self,
    unsigned int value) {
  self->m_hasItemChangeListeners = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickLayoutPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickLayoutPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickLayoutPrivate>());
}
