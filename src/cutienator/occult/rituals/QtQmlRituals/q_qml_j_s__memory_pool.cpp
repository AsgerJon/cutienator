//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmljsmemorypool_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsmemorypool_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QQmlJS::MemoryPool::MemoryPool()
extern "C" Q_DECL_EXPORT
QQmlJS::MemoryPool *ritual_ZN6QQmlJS10MemoryPoolC1Ev() {
  return new QQmlJS::MemoryPool();
}

//  QQmlJS::MemoryPool::~MemoryPool()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS10MemoryPoolD1Ev(QQmlJS::MemoryPool *self) {
  delete self;
}

//  void *QQmlJS::MemoryPool::allocate(size_t size)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QQmlJS10MemoryPool8allocateEm(
    QQmlJS::MemoryPool *self,
    size_t size) {
  return self->allocate(size);
}

//  void QQmlJS::MemoryPool::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlJS10MemoryPool5resetEv(QQmlJS::MemoryPool *self) {
  self->reset();
}

//  QStringView QQmlJS::MemoryPool::newString(QString string)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QQmlJS10MemoryPool9newStringE7QString(
    QQmlJS::MemoryPool *self,
    const QString *string) {
  return new QString(self->newString(*string).toString());
}

//  void *QQmlJS::MemoryPool::allocate_helper(size_t size)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QQmlJS10MemoryPool15allocate_helperEm(
    QQmlJS::MemoryPool *self,
    size_t size) {
  return self->allocate_helper(size);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member int QQmlJS::MemoryPool::_allocatedBlocks
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS10MemoryPool16_allocatedBlocks(
    QQmlJS::MemoryPool *self) {
  return self->_allocatedBlocks;
}

//  writes the data member int QQmlJS::MemoryPool::_allocatedBlocks
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS10MemoryPool16_allocatedBlocks(
    QQmlJS::MemoryPool *self,
    int value) {
  self->_allocatedBlocks = value;
}

//  reads the data member int QQmlJS::MemoryPool::_blockCount
extern "C" Q_DECL_EXPORT
int ritual_get_6QQmlJS10MemoryPool11_blockCount(QQmlJS::MemoryPool *self) {
  return self->_blockCount;
}

//  writes the data member int QQmlJS::MemoryPool::_blockCount
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS10MemoryPool11_blockCount(
    QQmlJS::MemoryPool *self,
    int value) {
  self->_blockCount = value;
}

//  reads the data member char * QQmlJS::MemoryPool::_ptr
extern "C" Q_DECL_EXPORT
char *ritual_get_6QQmlJS10MemoryPool4_ptr(QQmlJS::MemoryPool *self) {
  return self->_ptr;
}

//  writes the data member char * QQmlJS::MemoryPool::_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS10MemoryPool4_ptr(
    QQmlJS::MemoryPool *self,
    char *value) {
  self->_ptr = value;
}

//  reads the data member char * QQmlJS::MemoryPool::_end
extern "C" Q_DECL_EXPORT
char *ritual_get_6QQmlJS10MemoryPool4_end(QQmlJS::MemoryPool *self) {
  return self->_end;
}

//  writes the data member char * QQmlJS::MemoryPool::_end
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS10MemoryPool4_end(
    QQmlJS::MemoryPool *self,
    char *value) {
  self->_end = value;
}

//  reads the data member QStringList QQmlJS::MemoryPool::strings
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_6QQmlJS10MemoryPool7strings(
    QQmlJS::MemoryPool *self) {
  return &self->strings;
}

//  writes the data member QStringList QQmlJS::MemoryPool::strings
extern "C" Q_DECL_EXPORT
void ritual_set_6QQmlJS10MemoryPool7strings(
    QQmlJS::MemoryPool *self,
    const QList<QString> *value) {
  self->strings = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJS::MemoryPool, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJS_MemoryPool() {
  return new QMetaType(QMetaType::fromType<QQmlJS::MemoryPool>());
}
