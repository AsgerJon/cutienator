//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionFocusRect::QStyleOptionFocusRect()
extern "C" Q_DECL_EXPORT
QStyleOptionFocusRect *ritual_ZN21QStyleOptionFocusRectC1Ev() {
  return new QStyleOptionFocusRect();
}

//  QStyleOptionFocusRect::QStyleOptionFocusRect(const QStyleOptionFocusRect
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionFocusRect *ritual_ZN21QStyleOptionFocusRectC1ERKS_(
    const QStyleOptionFocusRect *other) {
  return new QStyleOptionFocusRect(*other);
}

//  QStyleOptionFocusRect &QStyleOptionFocusRect::operator=(const
//      QStyleOptionFocusRect &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionFocusRect *ritual_ZN21QStyleOptionFocusRectaSERKS_(
    QStyleOptionFocusRect *self,
    const QStyleOptionFocusRect *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionFocusRect::QStyleOptionFocusRect(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionFocusRect *ritual_ZN21QStyleOptionFocusRectC1Ei(int version) {
  return new QStyleOptionFocusRect(version);
}

//  QStyleOptionFocusRect::~QStyleOptionFocusRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QStyleOptionFocusRectD1Ev(QStyleOptionFocusRect *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  reads the data member QColor QStyleOptionFocusRect::backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QStyleOptionFocusRect15backgroundColor(
    QStyleOptionFocusRect *self) {
  return &self->backgroundColor;
}

//  writes the data member QColor QStyleOptionFocusRect::backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QStyleOptionFocusRect15backgroundColor(
    QStyleOptionFocusRect *self,
    const QColor *value) {
  self->backgroundColor = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionFocusRect, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionFocusRect() {
  return new QMetaType(QMetaType::fromType<QStyleOptionFocusRect>());
}
