//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qplatformmediaformatinfo_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qplatformmediaformatinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>

//  QDebug operator<<(QDebug dbg, const CodecMap &m)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRKN24QPlatformMediaFormatInfo8CodecMapE(
    const QDebug *dbg,
    const QPlatformMediaFormatInfo::CodecMap *m) {
  return new QDebug(operator<<(*dbg, *m));
}

//  QPlatformMediaFormatInfo::CodecMap::~CodecMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QPlatformMediaFormatInfo8CodecMapD1Ev(
    QPlatformMediaFormatInfo::CodecMap *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QPlatformMediaFormatInfo::CodecMap::CodecMap()
extern "C" Q_DECL_EXPORT
QPlatformMediaFormatInfo::CodecMap *ritual_ZN24QPlatformMediaFormatInfo8CodecMapC1Ev() {
  return new QPlatformMediaFormatInfo::CodecMap();
}

//  QPlatformMediaFormatInfo::CodecMap::CodecMap(const
//      QPlatformMediaFormatInfo::CodecMap &other)
extern "C" Q_DECL_EXPORT
QPlatformMediaFormatInfo::CodecMap *ritual_ZN24QPlatformMediaFormatInfo8CodecMapC1ERKS0_(
    const QPlatformMediaFormatInfo::CodecMap *other) {
  return new QPlatformMediaFormatInfo::CodecMap(*other);
}

//  reads the data member QMediaFormat::FileFormat
//      QPlatformMediaFormatInfo::CodecMap::format
extern "C" Q_DECL_EXPORT
QMediaFormat::FileFormat ritual_get_24QPlatformMediaFormatInfo8CodecMap6format(
    QPlatformMediaFormatInfo::CodecMap *self) {
  return self->format;
}

//  writes the data member QMediaFormat::FileFormat
//      QPlatformMediaFormatInfo::CodecMap::format
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformMediaFormatInfo8CodecMap6format(
    QPlatformMediaFormatInfo::CodecMap *self,
    QMediaFormat::FileFormat value) {
  self->format = value;
}

//  reads the data member QList<QMediaFormat::AudioCodec>
//      QPlatformMediaFormatInfo::CodecMap::audio
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::AudioCodec> *ritual_get_24QPlatformMediaFormatInfo8CodecMap5audio(
    QPlatformMediaFormatInfo::CodecMap *self) {
  return &self->audio;
}

//  writes the data member QList<QMediaFormat::AudioCodec>
//      QPlatformMediaFormatInfo::CodecMap::audio
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformMediaFormatInfo8CodecMap5audio(
    QPlatformMediaFormatInfo::CodecMap *self,
    const QList<QMediaFormat::AudioCodec> *value) {
  self->audio = *value;
}

//  reads the data member QList<QMediaFormat::VideoCodec>
//      QPlatformMediaFormatInfo::CodecMap::video
extern "C" Q_DECL_EXPORT
QList<QMediaFormat::VideoCodec> *ritual_get_24QPlatformMediaFormatInfo8CodecMap5video(
    QPlatformMediaFormatInfo::CodecMap *self) {
  return &self->video;
}

//  writes the data member QList<QMediaFormat::VideoCodec>
//      QPlatformMediaFormatInfo::CodecMap::video
extern "C" Q_DECL_EXPORT
void ritual_set_24QPlatformMediaFormatInfo8CodecMap5video(
    QPlatformMediaFormatInfo::CodecMap *self,
    const QList<QMediaFormat::VideoCodec> *value) {
  self->video = *value;
}

//  QList<QPlatformMediaFormatInfo::CodecMap>::QList()
extern "C" Q_DECL_EXPORT
QList<QPlatformMediaFormatInfo::CodecMap> *ritual_list_make_QPlatformMediaFormatInfo__CodecMap() {
  return new QList<QPlatformMediaFormatInfo::CodecMap>();
}

//  void QList<QPlatformMediaFormatInfo::CodecMap>::append(const
//      QPlatformMediaFormatInfo::CodecMap &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPlatformMediaFormatInfo__CodecMap(
    QList<QPlatformMediaFormatInfo::CodecMap> *self,
    const QPlatformMediaFormatInfo::CodecMap *element) {
  self->append(*element);
}

//  qsizetype QList<QPlatformMediaFormatInfo::CodecMap>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPlatformMediaFormatInfo__CodecMap(
    const QList<QPlatformMediaFormatInfo::CodecMap> *self) {
  return self->size();
}

//  const QPlatformMediaFormatInfo::CodecMap
//      &QList<QPlatformMediaFormatInfo::CodecMap>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPlatformMediaFormatInfo::CodecMap *ritual_list_at_QPlatformMediaFormatInfo__CodecMap(
    const QList<QPlatformMediaFormatInfo::CodecMap> *self,
    long long index) {
  return new QPlatformMediaFormatInfo::CodecMap(self->at(index));
}

//  QList<QPlatformMediaFormatInfo::CodecMap>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPlatformMediaFormatInfo__CodecMap(
    QList<QPlatformMediaFormatInfo::CodecMap> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformMediaFormatInfo::CodecMap, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformMediaFormatInfo_CodecMap() {
  return new QMetaType(QMetaType::fromType<QPlatformMediaFormatInfo::CodecMap>());
}

//  the QMetaType of QList<QPlatformMediaFormatInfo::CodecMap>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPlatformMediaFormatInfo__CodecMap() {
  return new QMetaType(QMetaType::fromType<QList<QPlatformMediaFormatInfo::CodecMap>>());
}

//  the QMetaSequence of QList<QPlatformMediaFormatInfo::CodecMap>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPlatformMediaFormatInfo__CodecMap() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPlatformMediaFormatInfo::CodecMap>>());
}
