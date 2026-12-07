//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/proceduralmesh_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DHelpers/private/qtquick3dhelpersglobal_p.h>
#include <QtQuick3DHelpers/QtQuick3DHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DHelpers/private/proceduralmesh_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *ProceduralMeshSubset::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20ProceduralMeshSubset10metaObjectEv(
    const ProceduralMeshSubset *self) {
  return self->metaObject();
}

//  void *ProceduralMeshSubset::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20ProceduralMeshSubset11qt_metacastEPKc(
    ProceduralMeshSubset *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ProceduralMeshSubset::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20ProceduralMeshSubset11qt_metacallEN11QMetaObject4CallEiPPv(
    ProceduralMeshSubset *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ProceduralMeshSubset::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20ProceduralMeshSubset2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ProceduralMeshSubset::tr(s, c, n));
}

//  int ProceduralMeshSubset::offset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20ProceduralMeshSubset6offsetEv(
    const ProceduralMeshSubset *self) {
  return self->offset();
}

//  void ProceduralMeshSubset::setOffset(int newOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset9setOffsetEi(
    ProceduralMeshSubset *self,
    int newOffset) {
  self->setOffset(newOffset);
}

//  int ProceduralMeshSubset::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20ProceduralMeshSubset5countEv(
    const ProceduralMeshSubset *self) {
  return self->count();
}

//  void ProceduralMeshSubset::setCount(int newCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset8setCountEi(
    ProceduralMeshSubset *self,
    int newCount) {
  self->setCount(newCount);
}

//  QString ProceduralMeshSubset::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20ProceduralMeshSubset4nameEv(
    const ProceduralMeshSubset *self) {
  return new QString(self->name());
}

//  void ProceduralMeshSubset::setName(const QString &newName)
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset7setNameERK7QString(
    ProceduralMeshSubset *self,
    const QString *newName) {
  self->setName(*newName);
}

//  void ProceduralMeshSubset::offsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset13offsetChangedEv(
    ProceduralMeshSubset *self) {
  self->offsetChanged();
}

//  void ProceduralMeshSubset::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset12countChangedEv(
    ProceduralMeshSubset *self) {
  self->countChanged();
}

//  void ProceduralMeshSubset::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset11nameChangedEv(
    ProceduralMeshSubset *self) {
  self->nameChanged();
}

//  void ProceduralMeshSubset::isDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20ProceduralMeshSubset7isDirtyEv(ProceduralMeshSubset *self) {
  self->isDirty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  ProceduralMeshSubset::ProceduralMeshSubset()
extern "C" Q_DECL_EXPORT
ProceduralMeshSubset *ritual_ZN20ProceduralMeshSubsetC1Ev() {
  return new ProceduralMeshSubset();
}

//  reads the data member int ProceduralMeshSubset::m_offset
extern "C" Q_DECL_EXPORT
int ritual_get_20ProceduralMeshSubset8m_offset(ProceduralMeshSubset *self) {
  return self->m_offset;
}

//  writes the data member int ProceduralMeshSubset::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_20ProceduralMeshSubset8m_offset(
    ProceduralMeshSubset *self,
    int value) {
  self->m_offset = value;
}

//  reads the data member int ProceduralMeshSubset::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_20ProceduralMeshSubset7m_count(ProceduralMeshSubset *self) {
  return self->m_count;
}

//  writes the data member int ProceduralMeshSubset::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_20ProceduralMeshSubset7m_count(
    ProceduralMeshSubset *self,
    int value) {
  self->m_count = value;
}

//  reads the data member QString ProceduralMeshSubset::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_20ProceduralMeshSubset6m_name(
    ProceduralMeshSubset *self) {
  return new QString(self->m_name);
}

//  writes the data member QString ProceduralMeshSubset::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_20ProceduralMeshSubset6m_name(
    ProceduralMeshSubset *self,
    const QString *value) {
  self->m_name = *value;
}

//  QList<ProceduralMeshSubset *>::QList()
extern "C" Q_DECL_EXPORT
QList<ProceduralMeshSubset *> *ritual_list_make_ProceduralMeshSubset_ptr() {
  return new QList<ProceduralMeshSubset *>();
}

//  void QList<ProceduralMeshSubset *>::append(const ProceduralMeshSubset *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_ProceduralMeshSubset_ptr(
    QList<ProceduralMeshSubset *> *self,
    ProceduralMeshSubset *element) {
  self->append(element);
}

//  qsizetype QList<ProceduralMeshSubset *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_ProceduralMeshSubset_ptr(
    const QList<ProceduralMeshSubset *> *self) {
  return self->size();
}

//  const ProceduralMeshSubset * &QList<ProceduralMeshSubset *>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
ProceduralMeshSubset *ritual_list_at_ProceduralMeshSubset_ptr(
    const QList<ProceduralMeshSubset *> *self,
    long long index) {
  return self->at(index);
}

//  QList<ProceduralMeshSubset *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_ProceduralMeshSubset_ptr(
    QList<ProceduralMeshSubset *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<ProceduralMeshSubset *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_ProceduralMeshSubset_ptr() {
  return new QMetaType(QMetaType::fromType<QList<ProceduralMeshSubset *>>());
}

//  the QMetaSequence of QList<ProceduralMeshSubset *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_ProceduralMeshSubset_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<ProceduralMeshSubset *>>());
}
