//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSpiTextRange::~QSpiTextRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSpiTextRangeD1Ev(QSpiTextRange *self) {
  delete self;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
#if QT_CONFIG(accessibility)
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QSpiTextRange::QSpiTextRange()
extern "C" Q_DECL_EXPORT
QSpiTextRange *ritual_ZN13QSpiTextRangeC1Ev() {
  return new QSpiTextRange();
}

//  QSpiTextRange::QSpiTextRange(const QSpiTextRange &other)
extern "C" Q_DECL_EXPORT
QSpiTextRange *ritual_ZN13QSpiTextRangeC1ERKS_(const QSpiTextRange *other) {
  return new QSpiTextRange(*other);
}

//  reads the data member int QSpiTextRange::startOffset
extern "C" Q_DECL_EXPORT
int ritual_get_13QSpiTextRange11startOffset(QSpiTextRange *self) {
  return self->startOffset;
}

//  writes the data member int QSpiTextRange::startOffset
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiTextRange11startOffset(
    QSpiTextRange *self,
    int value) {
  self->startOffset = value;
}

//  reads the data member int QSpiTextRange::endOffset
extern "C" Q_DECL_EXPORT
int ritual_get_13QSpiTextRange9endOffset(QSpiTextRange *self) {
  return self->endOffset;
}

//  writes the data member int QSpiTextRange::endOffset
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiTextRange9endOffset(QSpiTextRange *self, int value) {
  self->endOffset = value;
}

//  reads the data member QString QSpiTextRange::contents
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QSpiTextRange8contents(QSpiTextRange *self) {
  return new QString(self->contents);
}

//  writes the data member QString QSpiTextRange::contents
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiTextRange8contents(
    QSpiTextRange *self,
    const QString *value) {
  self->contents = *value;
}

//  reads the data member QVariant QSpiTextRange::v
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_13QSpiTextRange1v(QSpiTextRange *self) {
  return &self->v;
}

//  writes the data member QVariant QSpiTextRange::v
extern "C" Q_DECL_EXPORT
void ritual_set_13QSpiTextRange1v(
    QSpiTextRange *self,
    const QVariant *value) {
  self->v = *value;
}

#endif  // QT_CONFIG(accessibility)
#endif  // __has_include(<QtGui/6.12.0/QtGui/private/qspi_struct_marshallers_p.h>)
