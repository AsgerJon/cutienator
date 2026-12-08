//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickLayouts/6.12.0/QtQuickLayouts/private/qquicklinearlayout_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickLayouts/private/qquicklayoutglobal_p.h>
#include <QtQuickLayouts/QtQuickLayouts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickLayouts/private/qquicklinearlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickGridLayoutPrivate that Python can take functions over in. Every QQuickGridLayoutPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickGridLayoutPrivateCall0)(const void *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall1)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall2)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickGridLayoutPrivateCall3)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall4)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickGridLayoutPrivateCall5)(const void *, int, int *);
typedef qreal (*CuteQQuickGridLayoutPrivateCall6)(const void *, int *);
typedef qreal (*CuteQQuickGridLayoutPrivateCall7)(const void *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall8)(const void *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall9)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickGridLayoutPrivateCall10)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickGridLayoutPrivateCall11)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickGridLayoutPrivateCall12)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickGridLayoutPrivateCall13)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickGridLayoutPrivateCall14)(const void *, bool, int *);
typedef void * (*CuteQQuickGridLayoutPrivateCall15)(const void *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall16)(const void *, int *);
typedef void (*CuteQQuickGridLayoutPrivateCall17)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickGridLayoutPrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickGridLayoutPrivate : public QQuickGridLayoutPrivate {
public:
  using QQuickGridLayoutPrivate::QQuickGridLayoutPrivate;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[9] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[12] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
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

  //  void QQuickGridLayoutBasePrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall0 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickGridLayoutBasePrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall1 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall1>(taken[1]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall2 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall3 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall3>(taken[3]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall4 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall4>(taken[4]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall5 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall5>(taken[5]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall6 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall6>(taken[6]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall7 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall7>(taken[7]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall8 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall9 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall10 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall10>(taken[10]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall11 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall11>(taken[11]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall12 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall12>(taken[12]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall13 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall13>(taken[13]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall14 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall14>(taken[14]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall15 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall15>(taken[15]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall16 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickGridLayoutPrivateCall17 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall17>(taken[17]);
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
      CuteQQuickGridLayoutPrivateCall18 call = reinterpret_cast<CuteQQuickGridLayoutPrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickGridLayout *QQuickGridLayoutPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickGridLayout *ritual_ZN23QQuickGridLayoutPrivate6q_funcEv(
    QQuickGridLayoutPrivate *self) {
  return self->q_func();
}

//  const QQuickGridLayout *QQuickGridLayoutPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickGridLayout *ritual_ZNK23QQuickGridLayoutPrivate6q_funcEv(
    const QQuickGridLayoutPrivate *self) {
  return self->q_func();
}

//  QQuickGridLayoutPrivate::QQuickGridLayoutPrivate()
extern "C" Q_DECL_EXPORT
QQuickGridLayoutPrivate *ritual_ZN23QQuickGridLayoutPrivateC1Ev() {
  return new CuteQQuickGridLayoutPrivate();
}

//  a Python function taken by a CuteQQuickGridLayoutPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickGridLayoutPrivate(
    QQuickGridLayoutPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickGridLayoutPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QQuickGridLayoutPrivate::columns
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuickGridLayoutPrivate7columns(
    QQuickGridLayoutPrivate *self) {
  return self->columns;
}

//  writes the data member int QQuickGridLayoutPrivate::columns
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickGridLayoutPrivate7columns(
    QQuickGridLayoutPrivate *self,
    int value) {
  self->columns = value;
}

//  reads the data member int QQuickGridLayoutPrivate::rows
extern "C" Q_DECL_EXPORT
int ritual_get_23QQuickGridLayoutPrivate4rows(
    QQuickGridLayoutPrivate *self) {
  return self->rows;
}

//  writes the data member int QQuickGridLayoutPrivate::rows
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickGridLayoutPrivate4rows(
    QQuickGridLayoutPrivate *self,
    int value) {
  self->rows = value;
}

//  reads the data member QQuickGridLayout::Flow
//      QQuickGridLayoutPrivate::flow
extern "C" Q_DECL_EXPORT
QQuickGridLayout::Flow ritual_get_23QQuickGridLayoutPrivate4flow(
    QQuickGridLayoutPrivate *self) {
  return self->flow;
}

//  writes the data member QQuickGridLayout::Flow
//      QQuickGridLayoutPrivate::flow
extern "C" Q_DECL_EXPORT
void ritual_set_23QQuickGridLayoutPrivate4flow(
    QQuickGridLayoutPrivate *self,
    QQuickGridLayout::Flow value) {
  self->flow = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickGridLayoutPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickGridLayoutPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickGridLayoutPrivate>());
}
