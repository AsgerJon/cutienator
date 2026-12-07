//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QFontEngine::Holder::Holder()
extern "C" Q_DECL_EXPORT
QFontEngine::Holder *ritual_ZN11QFontEngine6HolderC1Ev() {
  return new QFontEngine::Holder();
}

//  QFontEngine::Holder::Holder(void *p, qt_destroy_func_t d)
extern "C" Q_DECL_EXPORT
QFontEngine::Holder *ritual_ZN11QFontEngine6HolderC1EPvPFvS1_E(
    void *p,
    void *d) {
  return new QFontEngine::Holder(p, reinterpret_cast<qt_destroy_func_t>(d));
}

//  QFontEngine::Holder::~Holder()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine6HolderD1Ev(QFontEngine::Holder *self) {
  delete self;
}

//  QFontEngine::Holder::Holder(Holder &&other)
extern "C" Q_DECL_EXPORT
QFontEngine::Holder *ritual_ZN11QFontEngine6HolderC1EOS0_(
    QFontEngine::Holder *other) {
  return new QFontEngine::Holder(std::move(*other));
}

//  Holder &QFontEngine::Holder::operator=(Holder &&other)
extern "C" Q_DECL_EXPORT
QFontEngine::Holder *ritual_ZN11QFontEngine6HolderaSEOS0_(
    QFontEngine::Holder *self,
    QFontEngine::Holder *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QFontEngine::Holder::swap(Holder &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine6Holder4swapERS0_(
    QFontEngine::Holder *self,
    QFontEngine::Holder *other) {
  self->swap(*other);
}

//  void *QFontEngine::Holder::get() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK11QFontEngine6Holder3getEv(const QFontEngine::Holder *self) {
  return self->get();
}

//  void *QFontEngine::Holder::release()
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QFontEngine6Holder7releaseEv(QFontEngine::Holder *self) {
  return self->release();
}

//  void QFontEngine::Holder::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine6Holder5resetEv(QFontEngine::Holder *self) {
  self->reset();
}

//  qt_destroy_func_t QFontEngine::Holder::get_deleter() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK11QFontEngine6Holder11get_deleterEv(
    const QFontEngine::Holder *self) {
  return reinterpret_cast<void *>(self->get_deleter());
}

//  bool QFontEngine::Holder::operator!() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine6HolderntEv(const QFontEngine::Holder *self) {
  return self->operator!();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member void * QFontEngine::Holder::ptr
extern "C" Q_DECL_EXPORT
void *ritual_get_11QFontEngine6Holder3ptr(QFontEngine::Holder *self) {
  return self->ptr;
}

//  writes the data member void * QFontEngine::Holder::ptr
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6Holder3ptr(
    QFontEngine::Holder *self,
    void *value) {
  self->ptr = value;
}

//  reads the data member qt_destroy_func_t QFontEngine::Holder::destroy_func
extern "C" Q_DECL_EXPORT
void *ritual_get_11QFontEngine6Holder12destroy_func(
    QFontEngine::Holder *self) {
  return reinterpret_cast<void *>(self->destroy_func);
}

//  writes the data member qt_destroy_func_t
//      QFontEngine::Holder::destroy_func
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6Holder12destroy_func(
    QFontEngine::Holder *self,
    void *value) {
  self->destroy_func = reinterpret_cast<qt_destroy_func_t>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFontEngine::Holder, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine_Holder() {
  return new QMetaType(QMetaType::fromType<QFontEngine::Holder>());
}
