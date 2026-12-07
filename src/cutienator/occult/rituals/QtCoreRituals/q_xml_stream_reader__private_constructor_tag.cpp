//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)
#include <QtCore/qxmlstream.h>

//  QXmlStreamReader::PrivateConstructorTag::PrivateConstructorTag()
extern "C" Q_DECL_EXPORT
QXmlStreamReader::PrivateConstructorTag *ritual_ZN16QXmlStreamReader21PrivateConstructorTagC1Ev() {
  return new QXmlStreamReader::PrivateConstructorTag();
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  QXmlStreamReader::PrivateConstructorTag::~PrivateConstructorTag()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QXmlStreamReader21PrivateConstructorTagD1Ev(
    QXmlStreamReader::PrivateConstructorTag *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstreamreader)

//  the QMetaType of QXmlStreamReader::PrivateConstructorTag, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamReader_PrivateConstructorTag() {
  return new QMetaType(QMetaType::fromType<QXmlStreamReader::PrivateConstructorTag>());
}

#endif  // QT_CONFIG(xmlstreamreader)
#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)
