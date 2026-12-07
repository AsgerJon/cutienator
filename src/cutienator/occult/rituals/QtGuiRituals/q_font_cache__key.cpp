//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfont_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfont_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontCache::Key::Key()
extern "C" Q_DECL_EXPORT
QFontCache::Key *ritual_ZN10QFontCache3KeyC1Ev() {
  return new QFontCache::Key();
}

//  QFontCache::Key::Key(const QFontDef &d, uchar c, bool m)
extern "C" Q_DECL_EXPORT
QFontCache::Key *ritual_ZN10QFontCache3KeyC1ERK8QFontDefhb(
    const QFontDef *d,
    uchar c,
    bool m) {
  return new QFontCache::Key(*d, c, m);
}

//  bool QFontCache::Key::operator<(const Key &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QFontCache3KeyltERKS0_(
    const QFontCache::Key *self,
    const QFontCache::Key *other) {
  return self->operator<(*other);
}

//  bool QFontCache::Key::operator==(const Key &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QFontCache3KeyeqERKS0_(
    const QFontCache::Key *self,
    const QFontCache::Key *other) {
  return self->operator==(*other);
}

//  QFontCache::Key::~Key()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QFontCache3KeyD1Ev(QFontCache::Key *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFontCache::Key::Key(const QFontCache::Key &other)
extern "C" Q_DECL_EXPORT
QFontCache::Key *ritual_ZN10QFontCache3KeyC1ERKS0_(
    const QFontCache::Key *other) {
  return new QFontCache::Key(*other);
}

//  reads the data member QFontDef QFontCache::Key::def
extern "C" Q_DECL_EXPORT
QFontDef *ritual_get_10QFontCache3Key3def(QFontCache::Key *self) {
  return &self->def;
}

//  writes the data member QFontDef QFontCache::Key::def
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache3Key3def(
    QFontCache::Key *self,
    const QFontDef *value) {
  self->def = *value;
}

//  reads the data member uchar QFontCache::Key::script
extern "C" Q_DECL_EXPORT
uchar ritual_get_10QFontCache3Key6script(QFontCache::Key *self) {
  return self->script;
}

//  writes the data member uchar QFontCache::Key::script
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache3Key6script(QFontCache::Key *self, uchar value) {
  self->script = value;
}

//  reads the data member uchar QFontCache::Key::multi
extern "C" Q_DECL_EXPORT
uchar ritual_get_10QFontCache3Key5multi(QFontCache::Key *self) {
  return self->multi;
}

//  writes the data member uchar QFontCache::Key::multi
extern "C" Q_DECL_EXPORT
void ritual_set_10QFontCache3Key5multi(QFontCache::Key *self, uchar value) {
  self->multi = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontCache::Key, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontCache_Key() {
  return new QMetaType(QMetaType::fromType<QFontCache::Key>());
}
