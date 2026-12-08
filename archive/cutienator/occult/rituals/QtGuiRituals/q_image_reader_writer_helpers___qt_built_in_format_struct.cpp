//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qimagereaderwriterhelpers_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qimagereaderwriterhelpers_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::~_qt_BuiltInFormatStr
//      uct()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QImageReaderWriterHelpers23_qt_BuiltInFormatStructD1Ev(
    QImageReaderWriterHelpers::_qt_BuiltInFormatStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::_qt_BuiltInFormatStru
//      ct()
extern "C" Q_DECL_EXPORT
QImageReaderWriterHelpers::_qt_BuiltInFormatStruct *ritual_ZN25QImageReaderWriterHelpers23_qt_BuiltInFormatStructC1Ev() {
  return new QImageReaderWriterHelpers::_qt_BuiltInFormatStruct();
}

//  QImageReaderWriterHelpers::_qt_BuiltInFormatStruct::_qt_BuiltInFormatStru
//      ct(const QImageReaderWriterHelpers::_qt_BuiltInFormatStruct &other)
extern "C" Q_DECL_EXPORT
QImageReaderWriterHelpers::_qt_BuiltInFormatStruct *ritual_ZN25QImageReaderWriterHelpers23_qt_BuiltInFormatStructC1ERKS0_(
    const QImageReaderWriterHelpers::_qt_BuiltInFormatStruct *other) {
  return new QImageReaderWriterHelpers::_qt_BuiltInFormatStruct(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QImageReaderWriterHelpers::_qt_BuiltInFormatStruct, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QImageReaderWriterHelpers__qt_BuiltInFormatStruct() {
  return new QMetaType(QMetaType::fromType<QImageReaderWriterHelpers::_qt_BuiltInFormatStruct>());
}
