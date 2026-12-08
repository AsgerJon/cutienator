//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionProgressBar::QStyleOptionProgressBar()
extern "C" Q_DECL_EXPORT
QStyleOptionProgressBar *ritual_ZN23QStyleOptionProgressBarC1Ev() {
  return new QStyleOptionProgressBar();
}

//  QStyleOptionProgressBar::QStyleOptionProgressBar(const
//      QStyleOptionProgressBar &other)
extern "C" Q_DECL_EXPORT
QStyleOptionProgressBar *ritual_ZN23QStyleOptionProgressBarC1ERKS_(
    const QStyleOptionProgressBar *other) {
  return new QStyleOptionProgressBar(*other);
}

//  QStyleOptionProgressBar &QStyleOptionProgressBar::operator=(const
//      QStyleOptionProgressBar &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionProgressBar *ritual_ZN23QStyleOptionProgressBaraSERKS_(
    QStyleOptionProgressBar *self,
    const QStyleOptionProgressBar *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionProgressBar::QStyleOptionProgressBar(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionProgressBar *ritual_ZN23QStyleOptionProgressBarC1Ei(
    int version) {
  return new QStyleOptionProgressBar(version);
}

//  QStyleOptionProgressBar::~QStyleOptionProgressBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QStyleOptionProgressBarD1Ev(QStyleOptionProgressBar *self) {
  delete self;
}

//  reads the data member int QStyleOptionProgressBar::minimum
extern "C" Q_DECL_EXPORT
int ritual_get_23QStyleOptionProgressBar7minimum(
    QStyleOptionProgressBar *self) {
  return self->minimum;
}

//  writes the data member int QStyleOptionProgressBar::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar7minimum(
    QStyleOptionProgressBar *self,
    int value) {
  self->minimum = value;
}

//  reads the data member int QStyleOptionProgressBar::maximum
extern "C" Q_DECL_EXPORT
int ritual_get_23QStyleOptionProgressBar7maximum(
    QStyleOptionProgressBar *self) {
  return self->maximum;
}

//  writes the data member int QStyleOptionProgressBar::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar7maximum(
    QStyleOptionProgressBar *self,
    int value) {
  self->maximum = value;
}

//  reads the data member int QStyleOptionProgressBar::progress
extern "C" Q_DECL_EXPORT
int ritual_get_23QStyleOptionProgressBar8progress(
    QStyleOptionProgressBar *self) {
  return self->progress;
}

//  writes the data member int QStyleOptionProgressBar::progress
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar8progress(
    QStyleOptionProgressBar *self,
    int value) {
  self->progress = value;
}

//  reads the data member QString QStyleOptionProgressBar::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QStyleOptionProgressBar4text(
    QStyleOptionProgressBar *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionProgressBar::text
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar4text(
    QStyleOptionProgressBar *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment
//      QStyleOptionProgressBar::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_23QStyleOptionProgressBar13textAlignment(
    QStyleOptionProgressBar *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QStyleOptionProgressBar::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar13textAlignment(
    QStyleOptionProgressBar *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member bool QStyleOptionProgressBar::textVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_23QStyleOptionProgressBar11textVisible(
    QStyleOptionProgressBar *self) {
  return self->textVisible;
}

//  writes the data member bool QStyleOptionProgressBar::textVisible
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar11textVisible(
    QStyleOptionProgressBar *self,
    bool value) {
  self->textVisible = value;
}

//  reads the data member bool QStyleOptionProgressBar::invertedAppearance
extern "C" Q_DECL_EXPORT
bool ritual_get_23QStyleOptionProgressBar18invertedAppearance(
    QStyleOptionProgressBar *self) {
  return self->invertedAppearance;
}

//  writes the data member bool QStyleOptionProgressBar::invertedAppearance
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar18invertedAppearance(
    QStyleOptionProgressBar *self,
    bool value) {
  self->invertedAppearance = value;
}

//  reads the data member bool QStyleOptionProgressBar::bottomToTop
extern "C" Q_DECL_EXPORT
bool ritual_get_23QStyleOptionProgressBar11bottomToTop(
    QStyleOptionProgressBar *self) {
  return self->bottomToTop;
}

//  writes the data member bool QStyleOptionProgressBar::bottomToTop
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleOptionProgressBar11bottomToTop(
    QStyleOptionProgressBar *self,
    bool value) {
  self->bottomToTop = value;
}

//  the QMetaType of QStyleOptionProgressBar, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionProgressBar() {
  return new QMetaType(QMetaType::fromType<QStyleOptionProgressBar>());
}
