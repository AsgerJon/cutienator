//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontCache::Engine::Engine()
extern "C" Q_DECL_EXPORT
QFontCache::Engine *ritual_ZN10QFontCache6EngineC1Ev() {
  return new QFontCache::Engine();
}

//  QFontCache::Engine::Engine(QFontEngine *d)
extern "C" Q_DECL_EXPORT
QFontCache::Engine *ritual_ZN10QFontCache6EngineC1EP11QFontEngine(
    QFontEngine *d) {
  return new QFontCache::Engine(d);
}

//  QFontCache::Engine::~Engine()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache6EngineD1Ev(QFontCache::Engine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFontCache::Engine::Engine(const QFontCache::Engine &other)
extern "C" Q_DECL_EXPORT
QFontCache::Engine *ritual_ZN10QFontCache6EngineC1ERKS0_(
    const QFontCache::Engine *other) {
  return new QFontCache::Engine(*other);
}

//  reads the data member QFontEngine * QFontCache::Engine::data
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_get_10QFontCache6Engine4data(QFontCache::Engine *self) {
  return self->data;
}

//  writes the data member QFontEngine * QFontCache::Engine::data
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache6Engine4data(
    QFontCache::Engine *self,
    QFontEngine *value) {
  self->data = value;
}

//  reads the data member uint QFontCache::Engine::timestamp
extern "C" Q_DECL_EXPORT
uint ritual_get_10QFontCache6Engine9timestamp(QFontCache::Engine *self) {
  return self->timestamp;
}

//  writes the data member uint QFontCache::Engine::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache6Engine9timestamp(
    QFontCache::Engine *self,
    uint value) {
  self->timestamp = value;
}

//  reads the data member uint QFontCache::Engine::hits
extern "C" Q_DECL_EXPORT
uint ritual_get_10QFontCache6Engine4hits(QFontCache::Engine *self) {
  return self->hits;
}

//  writes the data member uint QFontCache::Engine::hits
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache6Engine4hits(
    QFontCache::Engine *self,
    uint value) {
  self->hits = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontCache::Engine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontCache_Engine() {
  return new QMetaType(QMetaType::fromType<QFontCache::Engine>());
}
