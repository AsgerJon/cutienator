//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtCore/qmetatype.h>

//  QStyleOptionGroupBox::QStyleOptionGroupBox()
extern "C" Q_DECL_EXPORT
QStyleOptionGroupBox *ritual_ZN20QStyleOptionGroupBoxC1Ev() {
  return new QStyleOptionGroupBox();
}

//  QStyleOptionGroupBox::QStyleOptionGroupBox(const QStyleOptionGroupBox
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionGroupBox *ritual_ZN20QStyleOptionGroupBoxC1ERKS_(
    const QStyleOptionGroupBox *other) {
  return new QStyleOptionGroupBox(*other);
}

//  QStyleOptionGroupBox &QStyleOptionGroupBox::operator=(const
//      QStyleOptionGroupBox &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionGroupBox *ritual_ZN20QStyleOptionGroupBoxaSERKS_(
    QStyleOptionGroupBox *self,
    const QStyleOptionGroupBox *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionGroupBox::QStyleOptionGroupBox(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionGroupBox *ritual_ZN20QStyleOptionGroupBoxC1Ei(int version) {
  return new QStyleOptionGroupBox(version);
}

//  QStyleOptionGroupBox::~QStyleOptionGroupBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionGroupBoxD1Ev(QStyleOptionGroupBox *self) {
  delete self;
}

//  reads the data member QStyleOptionFrame::FrameFeatures
//      QStyleOptionGroupBox::features
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionGroupBox8features(QStyleOptionGroupBox *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member QStyleOptionFrame::FrameFeatures
//      QStyleOptionGroupBox::features
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionGroupBox8features(
    QStyleOptionGroupBox *self,
    int value) {
  self->features = QFlags<QStyleOptionFrame::FrameFeature>::fromInt(value);
}

//  reads the data member QString QStyleOptionGroupBox::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QStyleOptionGroupBox4text(QStyleOptionGroupBox *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionGroupBox::text
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionGroupBox4text(
    QStyleOptionGroupBox *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment QStyleOptionGroupBox::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionGroupBox13textAlignment(
    QStyleOptionGroupBox *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment QStyleOptionGroupBox::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionGroupBox13textAlignment(
    QStyleOptionGroupBox *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QColor QStyleOptionGroupBox::textColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QStyleOptionGroupBox9textColor(
    QStyleOptionGroupBox *self) {
  return &self->textColor;
}

//  writes the data member QColor QStyleOptionGroupBox::textColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionGroupBox9textColor(
    QStyleOptionGroupBox *self,
    const QColor *value) {
  self->textColor = *value;
}

//  reads the data member int QStyleOptionGroupBox::lineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionGroupBox9lineWidth(QStyleOptionGroupBox *self) {
  return self->lineWidth;
}

//  writes the data member int QStyleOptionGroupBox::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionGroupBox9lineWidth(
    QStyleOptionGroupBox *self,
    int value) {
  self->lineWidth = value;
}

//  reads the data member int QStyleOptionGroupBox::midLineWidth
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionGroupBox12midLineWidth(
    QStyleOptionGroupBox *self) {
  return self->midLineWidth;
}

//  writes the data member int QStyleOptionGroupBox::midLineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionGroupBox12midLineWidth(
    QStyleOptionGroupBox *self,
    int value) {
  self->midLineWidth = value;
}

//  the QMetaType of QStyleOptionGroupBox, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionGroupBox() {
  return new QMetaType(QMetaType::fromType<QStyleOptionGroupBox>());
}
