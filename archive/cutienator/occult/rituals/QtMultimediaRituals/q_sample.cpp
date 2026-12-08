//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qsamplecache_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the constructor 'QSample()' is taken
//  out, with its row. Qt declares it, private, and defines it nowhere,
//  so the library offers no such function and linking refused it.
//  Kept as it is when the generator runs again.
//  Edited by hand on 2026-12-07: 'ritual_meta_type_QSample' taken out, which
//  the finishing class run of 2026-12-07 added (MetaTypeExpert): the linker
//  refuses the QMetaType Qt's template 'QMetaType::fromType' makes of
//  QSample, as it needs 'QSample::QSample()', which no library of Qt offers,
//  and refuses it at no ritual alone, so Summon left the whole file out. A
//  retake adds it again; take it out again by hand.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qsamplecache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qurl.h>

//  QSample::~QSample()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSampleD1Ev(QSample *self) {
  delete self;
}

//  State QSample::state() const
extern "C" Q_DECL_EXPORT
QSample::State ritual_ZNK7QSample5stateEv(const QSample *self) {
  return self->state();
}

//  const QByteArray &QSample::data() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK7QSample4dataEv(const QSample *self) {
  return new QByteArray(self->data());
}

//  const QAudioFormat &QSample::format() const
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_ZNK7QSample6formatEv(const QSample *self) {
  return new QAudioFormat(self->format());
}

//  qsizetype QSample::frameCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK7QSample10frameCountEv(const QSample *self) {
  return self->frameCount();
}

//  void QSample::setError()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSample8setErrorEv(QSample *self) {
  self->setError();
}

//  void QSample::setData(QByteArray a0, QAudioFormat a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSample7setDataE10QByteArray12QAudioFormat(
    QSample *self,
    const QByteArray *a0,
    const QAudioFormat *a1) {
  self->setData(*a0, *a1);
}

//  QSample::QSample(QUrl url, QSampleCache *parent)
extern "C" Q_DECL_EXPORT
QSample *ritual_ZN7QSampleC1E4QUrlP12QSampleCache(
    const QUrl *url,
    QSampleCache *parent) {
  return new QSample(*url, parent);
}

//  QSample::QSample(QByteArray data, QAudioFormat format)
extern "C" Q_DECL_EXPORT
QSample *ritual_ZN7QSampleC1E10QByteArray12QAudioFormat(
    const QByteArray *data,
    const QAudioFormat *format) {
  return new QSample(*data, *format);
}

//  void QSample::clearParent()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QSample11clearParentEv(QSample *self) {
  self->clearParent();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSample::QSample(const QSample &other)
extern "C" Q_DECL_EXPORT
QSample *ritual_ZN7QSampleC1ERKS_(const QSample *other) {
  return new QSample(*other);
}

//  reads the data member QSampleCache * QSample::m_parent
extern "C" Q_DECL_EXPORT
QSampleCache *ritual_get_7QSample8m_parent(QSample *self) {
  return self->m_parent;
}

//  writes the data member QSampleCache * QSample::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_7QSample8m_parent(QSample *self, QSampleCache *value) {
  self->m_parent = value;
}

//  reads the data member QByteArray QSample::m_soundData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_7QSample11m_soundData(QSample *self) {
  return &self->m_soundData;
}

//  writes the data member QByteArray QSample::m_soundData
extern "C" Q_DECL_EXPORT
void ritual_set_7QSample11m_soundData(
    QSample *self,
    const QByteArray *value) {
  self->m_soundData = *value;
}

//  reads the data member QAudioFormat QSample::m_audioFormat
extern "C" Q_DECL_EXPORT
QAudioFormat *ritual_get_7QSample13m_audioFormat(QSample *self) {
  return &self->m_audioFormat;
}

//  writes the data member QAudioFormat QSample::m_audioFormat
extern "C" Q_DECL_EXPORT
void ritual_set_7QSample13m_audioFormat(
    QSample *self,
    const QAudioFormat *value) {
  self->m_audioFormat = *value;
}

//  reads the data member const QUrl QSample::m_url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_7QSample5m_url(QSample *self) {
  return new QUrl(self->m_url);
}

//  reads the data member State QSample::m_state
extern "C" Q_DECL_EXPORT
QSample::State ritual_get_7QSample7m_state(QSample *self) {
  return self->m_state;
}

//  writes the data member State QSample::m_state
extern "C" Q_DECL_EXPORT
void ritual_set_7QSample7m_state(QSample *self, QSample::State value) {
  self->m_state = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSpan<const float> QSample::dataAsFloatSpan() const
extern "C" Q_DECL_EXPORT
QSpan<const float> *ritual_ZNK7QSample15dataAsFloatSpanEv(
    const QSample *self) {
  return new QSpan<const float>(self->dataAsFloatSpan());
}

//  reads the data member const std::optional<SampleRate>
//      QSample::m_targetSampleRate
extern "C" Q_DECL_EXPORT
long long *ritual_get_7QSample18m_targetSampleRate(QSample *self) {
  static thread_local long long held;
  return [](const std::optional<QSample::SampleRate> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_targetSampleRate);
}

//  a QSpan<const float> a ritual of QSample gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSample__QSpan_const_float(QSpan<const float> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>
