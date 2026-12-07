//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOption::QStyleOption(int version, int type)
extern "C" Q_DECL_EXPORT
QStyleOption *ritual_ZN12QStyleOptionC1Eii(int version, int type) {
  return new QStyleOption(version, type);
}

//  QStyleOption::QStyleOption(const QStyleOption &other)
extern "C" Q_DECL_EXPORT
QStyleOption *ritual_ZN12QStyleOptionC1ERKS_(const QStyleOption *other) {
  return new QStyleOption(*other);
}

//  QStyleOption::~QStyleOption()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QStyleOptionD1Ev(QStyleOption *self) {
  delete self;
}

//  void QStyleOption::initFrom(const QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QStyleOption8initFromEPK7QWidget(
    QStyleOption *self,
    const QWidget *w) {
  self->initFrom(w);
}

//  QStyleOption &QStyleOption::operator=(const QStyleOption &other)
extern "C" Q_DECL_EXPORT
QStyleOption *ritual_ZN12QStyleOptionaSERKS_(
    QStyleOption *self,
    const QStyleOption *other) {
  return &(self->operator=(*other));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qpalette.h>

//  reads the data member int QStyleOption::version
extern "C" Q_DECL_EXPORT
int ritual_get_12QStyleOption7version(QStyleOption *self) {
  return self->version;
}

//  writes the data member int QStyleOption::version
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption7version(QStyleOption *self, int value) {
  self->version = value;
}

//  reads the data member int QStyleOption::type
extern "C" Q_DECL_EXPORT
int ritual_get_12QStyleOption4type(QStyleOption *self) {
  return self->type;
}

//  writes the data member int QStyleOption::type
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption4type(QStyleOption *self, int value) {
  self->type = value;
}

//  reads the data member QStyle::State QStyleOption::state
extern "C" Q_DECL_EXPORT
int ritual_get_12QStyleOption5state(QStyleOption *self) {
  return static_cast<int>(self->state.toInt());
}

//  writes the data member QStyle::State QStyleOption::state
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption5state(QStyleOption *self, int value) {
  self->state = QFlags<QStyle::StateFlag>::fromInt(value);
}

//  reads the data member Qt::LayoutDirection QStyleOption::direction
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_12QStyleOption9direction(QStyleOption *self) {
  return self->direction;
}

//  writes the data member Qt::LayoutDirection QStyleOption::direction
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption9direction(
    QStyleOption *self,
    Qt::LayoutDirection value) {
  self->direction = value;
}

//  reads the data member QRect QStyleOption::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_12QStyleOption4rect(QStyleOption *self) {
  return &self->rect;
}

//  writes the data member QRect QStyleOption::rect
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption4rect(QStyleOption *self, const QRect *value) {
  self->rect = *value;
}

//  reads the data member QFontMetrics QStyleOption::fontMetrics
extern "C" Q_DECL_EXPORT
QFontMetrics *ritual_get_12QStyleOption11fontMetrics(QStyleOption *self) {
  return &self->fontMetrics;
}

//  writes the data member QFontMetrics QStyleOption::fontMetrics
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption11fontMetrics(
    QStyleOption *self,
    const QFontMetrics *value) {
  self->fontMetrics = *value;
}

//  reads the data member QPalette QStyleOption::palette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_12QStyleOption7palette(QStyleOption *self) {
  return &self->palette;
}

//  writes the data member QPalette QStyleOption::palette
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption7palette(
    QStyleOption *self,
    const QPalette *value) {
  self->palette = *value;
}

//  reads the data member QObject * QStyleOption::styleObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_12QStyleOption11styleObject(QStyleOption *self) {
  return self->styleObject;
}

//  writes the data member QObject * QStyleOption::styleObject
extern "C" Q_DECL_EXPORT
void ritual_set_12QStyleOption11styleObject(
    QStyleOption *self,
    QObject *value) {
  self->styleObject = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOption, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOption() {
  return new QMetaType(QMetaType::fromType<QStyleOption>());
}
