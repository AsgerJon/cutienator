//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlayout_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QLayoutPrivate that Python can take functions over in. Every QLayoutPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQLayoutPrivateCall0)(const void *, int, QLayoutItem *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQLayoutPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQLayoutPrivate : public QLayoutPrivate {
public:
  using QLayoutPrivate::QLayoutPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QLayoutPrivate9replaceAtEiP11QLayoutItem")) {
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

  //  QLayoutItem *QLayoutPrivate::replaceAt(int a0, QLayoutItem *a1)
  QLayoutItem *replaceAt(int a0, QLayoutItem *a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQLayoutPrivateCall0 call = reinterpret_cast<CuteQLayoutPrivateCall0>(taken[0]);
      void * given = call(this, a0, a1, &handled);
      if (handled) return static_cast<QLayoutItem *>(given);
    }
    return QLayoutPrivate::replaceAt(a0, a1);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQLayoutPrivateCall1 call = reinterpret_cast<CuteQLayoutPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QLayout *QLayoutPrivate::q_func()
extern "C" Q_DECL_EXPORT
QLayout *ritual_ZN14QLayoutPrivate6q_funcEv(QLayoutPrivate *self) {
  return self->q_func();
}

//  const QLayout *QLayoutPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QLayout *ritual_ZNK14QLayoutPrivate6q_funcEv(
    const QLayoutPrivate *self) {
  return self->q_func();
}

//  QLayoutPrivate::QLayoutPrivate()
extern "C" Q_DECL_EXPORT
QLayoutPrivate *ritual_ZN14QLayoutPrivateC1Ev() {
  return new CuteQLayoutPrivate();
}

//  void QLayoutPrivate::getMargin(int *result, int userMargin,
//      QStyle::PixelMetric pm) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QLayoutPrivate9getMarginEPiiN6QStyle11PixelMetricE(
    const QLayoutPrivate *self,
    int *result,
    int userMargin,
    QStyle::PixelMetric pm) {
  self->getMargin(result, userMargin, pm);
}

//  void QLayoutPrivate::doResize()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLayoutPrivate8doResizeEv(QLayoutPrivate *self) {
  self->doResize();
}

//  void QLayoutPrivate::reparentChildWidgets(QWidget *mw)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLayoutPrivate20reparentChildWidgetsEP7QWidget(
    QLayoutPrivate *self,
    QWidget *mw) {
  self->reparentChildWidgets(mw);
}

//  bool QLayoutPrivate::checkWidget(QWidget *widget) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QLayoutPrivate11checkWidgetEP7QWidget(
    const QLayoutPrivate *self,
    QWidget *widget) {
  return self->checkWidget(widget);
}

//  bool QLayoutPrivate::checkLayout(QLayout *otherLayout) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QLayoutPrivate11checkLayoutEP7QLayout(
    const QLayoutPrivate *self,
    QLayout *otherLayout) {
  return self->checkLayout(otherLayout);
}

//  QWidgetItem *QLayoutPrivate::createWidgetItem(const QLayout *layout,
//      QWidget *widget)
extern "C" Q_DECL_EXPORT
QWidgetItem *ritual_ZN14QLayoutPrivate16createWidgetItemEPK7QLayoutP7QWidget(
    const QLayout *layout,
    QWidget *widget) {
  return QLayoutPrivate::createWidgetItem(layout, widget);
}

//  QSpacerItem *QLayoutPrivate::createSpacerItem(const QLayout *layout, int
//      w, int h, QSizePolicy::Policy hPolicy, QSizePolicy::Policy vPolicy)
extern "C" Q_DECL_EXPORT
QSpacerItem *ritual_ZN14QLayoutPrivate16createSpacerItemEPK7QLayoutiiN11QSizePolicy6PolicyES4_(
    const QLayout *layout,
    int w,
    int h,
    QSizePolicy::Policy hPolicy,
    QSizePolicy::Policy vPolicy) {
  return QLayoutPrivate::createSpacerItem(layout, w, h, hPolicy, vPolicy);
}

//  QLayoutItem *QLayoutPrivate::replaceAt(int a0, QLayoutItem *a1)
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_ZN14QLayoutPrivate9replaceAtEiP11QLayoutItem(
    QLayoutPrivate *self,
    int a0,
    QLayoutItem *a1) {
  return self->replaceAt(a0, a1);
}

//  a Python function taken by a CuteQLayoutPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLayoutPrivate(
    QLayoutPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLayoutPrivate *>(self)->take(key, call);
}

//  QLayoutItem *QLayoutPrivate::replaceAt(int a0, QLayoutItem *a1)
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_own_ZN14QLayoutPrivate9replaceAtEiP11QLayoutItem(
    QLayoutPrivate *self,
    int a0,
    QLayoutItem *a1) {
  return self->QLayoutPrivate::replaceAt(a0, a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  reads the data member int QLayoutPrivate::insideSpacing
extern "C" Q_DECL_EXPORT
int ritual_get_14QLayoutPrivate13insideSpacing(QLayoutPrivate *self) {
  return self->insideSpacing;
}

//  writes the data member int QLayoutPrivate::insideSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate13insideSpacing(
    QLayoutPrivate *self,
    int value) {
  self->insideSpacing = value;
}

//  reads the data member int QLayoutPrivate::userLeftMargin
extern "C" Q_DECL_EXPORT
int ritual_get_14QLayoutPrivate14userLeftMargin(QLayoutPrivate *self) {
  return self->userLeftMargin;
}

//  writes the data member int QLayoutPrivate::userLeftMargin
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate14userLeftMargin(
    QLayoutPrivate *self,
    int value) {
  self->userLeftMargin = value;
}

//  reads the data member int QLayoutPrivate::userTopMargin
extern "C" Q_DECL_EXPORT
int ritual_get_14QLayoutPrivate13userTopMargin(QLayoutPrivate *self) {
  return self->userTopMargin;
}

//  writes the data member int QLayoutPrivate::userTopMargin
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate13userTopMargin(
    QLayoutPrivate *self,
    int value) {
  self->userTopMargin = value;
}

//  reads the data member int QLayoutPrivate::userRightMargin
extern "C" Q_DECL_EXPORT
int ritual_get_14QLayoutPrivate15userRightMargin(QLayoutPrivate *self) {
  return self->userRightMargin;
}

//  writes the data member int QLayoutPrivate::userRightMargin
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate15userRightMargin(
    QLayoutPrivate *self,
    int value) {
  self->userRightMargin = value;
}

//  reads the data member int QLayoutPrivate::userBottomMargin
extern "C" Q_DECL_EXPORT
int ritual_get_14QLayoutPrivate16userBottomMargin(QLayoutPrivate *self) {
  return self->userBottomMargin;
}

//  writes the data member int QLayoutPrivate::userBottomMargin
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate16userBottomMargin(
    QLayoutPrivate *self,
    int value) {
  self->userBottomMargin = value;
}

//  reads the data member uint QLayoutPrivate::topLevel
extern "C" Q_DECL_EXPORT
uint ritual_get_14QLayoutPrivate8topLevel(QLayoutPrivate *self) {
  return self->topLevel;
}

//  writes the data member uint QLayoutPrivate::topLevel
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate8topLevel(QLayoutPrivate *self, uint value) {
  self->topLevel = value;
}

//  reads the data member uint QLayoutPrivate::enabled
extern "C" Q_DECL_EXPORT
uint ritual_get_14QLayoutPrivate7enabled(QLayoutPrivate *self) {
  return self->enabled;
}

//  writes the data member uint QLayoutPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate7enabled(QLayoutPrivate *self, uint value) {
  self->enabled = value;
}

//  reads the data member uint QLayoutPrivate::activated
extern "C" Q_DECL_EXPORT
uint ritual_get_14QLayoutPrivate9activated(QLayoutPrivate *self) {
  return self->activated;
}

//  writes the data member uint QLayoutPrivate::activated
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate9activated(
    QLayoutPrivate *self,
    uint value) {
  self->activated = value;
}

//  reads the data member uint QLayoutPrivate::autoNewChild
extern "C" Q_DECL_EXPORT
uint ritual_get_14QLayoutPrivate12autoNewChild(QLayoutPrivate *self) {
  return self->autoNewChild;
}

//  writes the data member uint QLayoutPrivate::autoNewChild
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate12autoNewChild(
    QLayoutPrivate *self,
    uint value) {
  self->autoNewChild = value;
}

//  reads the data member QLayout::SizeConstraint
//      QLayoutPrivate::horizontalConstraint
extern "C" Q_DECL_EXPORT
QLayout::SizeConstraint ritual_get_14QLayoutPrivate20horizontalConstraint(
    QLayoutPrivate *self) {
  return self->horizontalConstraint;
}

//  writes the data member QLayout::SizeConstraint
//      QLayoutPrivate::horizontalConstraint
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate20horizontalConstraint(
    QLayoutPrivate *self,
    QLayout::SizeConstraint value) {
  self->horizontalConstraint = value;
}

//  reads the data member QLayout::SizeConstraint
//      QLayoutPrivate::verticalConstraint
extern "C" Q_DECL_EXPORT
QLayout::SizeConstraint ritual_get_14QLayoutPrivate18verticalConstraint(
    QLayoutPrivate *self) {
  return self->verticalConstraint;
}

//  writes the data member QLayout::SizeConstraint
//      QLayoutPrivate::verticalConstraint
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate18verticalConstraint(
    QLayoutPrivate *self,
    QLayout::SizeConstraint value) {
  self->verticalConstraint = value;
}

//  reads the data member QRect QLayoutPrivate::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QLayoutPrivate4rect(QLayoutPrivate *self) {
  return &self->rect;
}

//  writes the data member QRect QLayoutPrivate::rect
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate4rect(
    QLayoutPrivate *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QWidget * QLayoutPrivate::menubar
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_14QLayoutPrivate7menubar(QLayoutPrivate *self) {
  return self->menubar;
}

//  writes the data member QWidget * QLayoutPrivate::menubar
extern "C" Q_DECL_EXPORT
void ritual_set_14QLayoutPrivate7menubar(
    QLayoutPrivate *self,
    QWidget *value) {
  self->menubar = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLayoutPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLayoutPrivate() {
  return new QMetaType(QMetaType::fromType<QLayoutPrivate>());
}
