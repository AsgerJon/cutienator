//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleOptionHeader::QStyleOptionHeader()
extern "C" Q_DECL_EXPORT
QStyleOptionHeader *ritual_ZN18QStyleOptionHeaderC1Ev() {
  return new QStyleOptionHeader();
}

//  QStyleOptionHeader::QStyleOptionHeader(const QStyleOptionHeader &other)
extern "C" Q_DECL_EXPORT
QStyleOptionHeader *ritual_ZN18QStyleOptionHeaderC1ERKS_(
    const QStyleOptionHeader *other) {
  return new QStyleOptionHeader(*other);
}

//  QStyleOptionHeader &QStyleOptionHeader::operator=(const
//      QStyleOptionHeader &a0)
extern "C" Q_DECL_EXPORT
QStyleOptionHeader *ritual_ZN18QStyleOptionHeaderaSERKS_(
    QStyleOptionHeader *self,
    const QStyleOptionHeader *a0) {
  return &(self->operator=(*a0));
}

//  QStyleOptionHeader::QStyleOptionHeader(int version)
extern "C" Q_DECL_EXPORT
QStyleOptionHeader *ritual_ZN18QStyleOptionHeaderC1Ei(int version) {
  return new QStyleOptionHeader(version);
}

//  QStyleOptionHeader::~QStyleOptionHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStyleOptionHeaderD1Ev(QStyleOptionHeader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qicon.h>

//  reads the data member int QStyleOptionHeader::section
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionHeader7section(QStyleOptionHeader *self) {
  return self->section;
}

//  writes the data member int QStyleOptionHeader::section
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader7section(
    QStyleOptionHeader *self,
    int value) {
  self->section = value;
}

//  reads the data member QString QStyleOptionHeader::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QStyleOptionHeader4text(QStyleOptionHeader *self) {
  return new QString(self->text);
}

//  writes the data member QString QStyleOptionHeader::text
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader4text(
    QStyleOptionHeader *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member Qt::Alignment QStyleOptionHeader::textAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionHeader13textAlignment(
    QStyleOptionHeader *self) {
  return static_cast<int>(self->textAlignment.toInt());
}

//  writes the data member Qt::Alignment QStyleOptionHeader::textAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader13textAlignment(
    QStyleOptionHeader *self,
    int value) {
  self->textAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QIcon QStyleOptionHeader::icon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_18QStyleOptionHeader4icon(QStyleOptionHeader *self) {
  return &self->icon;
}

//  writes the data member QIcon QStyleOptionHeader::icon
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader4icon(
    QStyleOptionHeader *self,
    const QIcon *value) {
  self->icon = *value;
}

//  reads the data member Qt::Alignment QStyleOptionHeader::iconAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_18QStyleOptionHeader13iconAlignment(
    QStyleOptionHeader *self) {
  return static_cast<int>(self->iconAlignment.toInt());
}

//  writes the data member Qt::Alignment QStyleOptionHeader::iconAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader13iconAlignment(
    QStyleOptionHeader *self,
    int value) {
  self->iconAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member SectionPosition QStyleOptionHeader::position
extern "C" Q_DECL_EXPORT
QStyleOptionHeader::SectionPosition ritual_get_18QStyleOptionHeader8position(
    QStyleOptionHeader *self) {
  return self->position;
}

//  writes the data member SectionPosition QStyleOptionHeader::position
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader8position(
    QStyleOptionHeader *self,
    QStyleOptionHeader::SectionPosition value) {
  self->position = value;
}

//  reads the data member SelectedPosition
//      QStyleOptionHeader::selectedPosition
extern "C" Q_DECL_EXPORT
QStyleOptionHeader::SelectedPosition ritual_get_18QStyleOptionHeader16selectedPosition(
    QStyleOptionHeader *self) {
  return self->selectedPosition;
}

//  writes the data member SelectedPosition
//      QStyleOptionHeader::selectedPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader16selectedPosition(
    QStyleOptionHeader *self,
    QStyleOptionHeader::SelectedPosition value) {
  self->selectedPosition = value;
}

//  reads the data member SortIndicator QStyleOptionHeader::sortIndicator
extern "C" Q_DECL_EXPORT
QStyleOptionHeader::SortIndicator ritual_get_18QStyleOptionHeader13sortIndicator(
    QStyleOptionHeader *self) {
  return self->sortIndicator;
}

//  writes the data member SortIndicator QStyleOptionHeader::sortIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader13sortIndicator(
    QStyleOptionHeader *self,
    QStyleOptionHeader::SortIndicator value) {
  self->sortIndicator = value;
}

//  reads the data member Qt::Orientation QStyleOptionHeader::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_18QStyleOptionHeader11orientation(
    QStyleOptionHeader *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation QStyleOptionHeader::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_18QStyleOptionHeader11orientation(
    QStyleOptionHeader *self,
    Qt::Orientation value) {
  self->orientation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleOptionHeader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleOptionHeader() {
  return new QMetaType(QMetaType::fromType<QStyleOptionHeader>());
}
