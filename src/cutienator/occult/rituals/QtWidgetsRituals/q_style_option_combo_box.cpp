//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionComboBox::QStyleOptionComboBox()
extern "C" Q_DECL_EXPORT
QStyleOptionComboBox *ritual_ZN20QStyleOptionComboBoxC1Ev() {
  return new QStyleOptionComboBox();
}

//  QStyleOptionComboBox::QStyleOptionComboBox(const QStyleOptionComboBox
//      &other)
extern "C" Q_DECL_EXPORT
QStyleOptionComboBox *ritual_ZN20QStyleOptionComboBoxC1ERKS_(
    const QStyleOptionComboBox *other) {
  return new QStyleOptionComboBox(*other);
}

//  QStyleOptionComboBox &QStyleOptionComboBox::operator=(const
//      QStyleOptionComboBox &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionComboBox *ritual_ZN20QStyleOptionComboBoxaSERKS_(
    QStyleOptionComboBox *self,
    const QStyleOptionComboBox *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionComboBox::QStyleOptionComboBox(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionComboBox *ritual_ZN20QStyleOptionComboBoxC1Ei(int version) {
  return new QStyleOptionComboBox(version);
}

//  QStyleOptionComboBox::~QStyleOptionComboBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QStyleOptionComboBoxD1Ev(QStyleOptionComboBox *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qsize.h>

//  reads the data member bool QStyleOptionComboBox::editable
extern "C" Q_DECL_EXPORT
bool ritual_get_20QStyleOptionComboBox8editable(QStyleOptionComboBox *self) {
  return self->editable;
}

//  writes the data member bool QStyleOptionComboBox::editable
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox8editable(
    QStyleOptionComboBox *self,
    bool value) {
  self->editable = value;
}

//  reads the data member QRect QStyleOptionComboBox::popupRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_20QStyleOptionComboBox9popupRect(
    QStyleOptionComboBox *self) {
  return &self->popupRect;
}

//  writes the data member QRect QStyleOptionComboBox::popupRect
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox9popupRect(
    QStyleOptionComboBox *self,
    const QRect *value) {
  self->popupRect = *value;
}

//  reads the data member bool QStyleOptionComboBox::frame
extern "C" Q_DECL_EXPORT
bool ritual_get_20QStyleOptionComboBox5frame(QStyleOptionComboBox *self) {
  return self->frame;
}

//  writes the data member bool QStyleOptionComboBox::frame
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox5frame(
    QStyleOptionComboBox *self,
    bool value) {
  self->frame = value;
}

//  reads the data member QString QStyleOptionComboBox::currentText
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QStyleOptionComboBox11currentText(
    QStyleOptionComboBox *self) {
  return new QString(self->currentText);
}

//  writes the data member QString QStyleOptionComboBox::currentText
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox11currentText(
    QStyleOptionComboBox *self,
    const QString *value) {
  self->currentText = *value;
}

//  reads the data member QIcon QStyleOptionComboBox::currentIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_20QStyleOptionComboBox11currentIcon(
    QStyleOptionComboBox *self) {
  return &self->currentIcon;
}

//  writes the data member QIcon QStyleOptionComboBox::currentIcon
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox11currentIcon(
    QStyleOptionComboBox *self,
    const QIcon *value) {
  self->currentIcon = *value;
}

//  reads the data member QSize QStyleOptionComboBox::iconSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_20QStyleOptionComboBox8iconSize(
    QStyleOptionComboBox *self) {
  return &self->iconSize;
}

//  writes the data member QSize QStyleOptionComboBox::iconSize
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox8iconSize(
    QStyleOptionComboBox *self,
    const QSize *value) {
  self->iconSize = *value;
}

//  reads the data member Qt::Alignment QStyleOptionComboBox::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QStyleOptionComboBox13textAlignment(
    QStyleOptionComboBox *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment QStyleOptionComboBox::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QStyleOptionComboBox13textAlignment(
    QStyleOptionComboBox *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionComboBox, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionComboBox() {
  return new QMetaType(QMetaType::fromType<QStyleOptionComboBox>());
}
