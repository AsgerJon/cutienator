//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QSSGCommand::QSSGCommand(CommandType inType)
extern "C" Q_DECL_EXPORT
QSSGCommand *ritual_ZN11QSSGCommandC1E11CommandType(CommandType inType) {
  return new QSSGCommand(inType);
}

//  QSSGCommand::~QSSGCommand()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSSGCommandD1Ev(QSSGCommand *self) {
  delete self;
}

//  const char *QSSGCommand::typeAsString() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK11QSSGCommand12typeAsStringEv(
    const QSSGCommand *self) {
  return self->typeAsString();
}

//  QString QSSGCommand::debugString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QSSGCommand11debugStringEv(const QSSGCommand *self) {
  return new QString(self->debugString());
}

//  void QSSGCommand::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QSSGCommand8addDebugER6QDebug(
    const QSSGCommand *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGCommand::QSSGCommand(const QSSGCommand &other)
extern "C" Q_DECL_EXPORT
QSSGCommand *ritual_ZN11QSSGCommandC1ERKS_(const QSSGCommand *other) {
  return new QSSGCommand(*other);
}

//  reads the data member CommandType QSSGCommand::m_type
extern "C" Q_DECL_EXPORT
CommandType ritual_get_11QSSGCommand6m_type(QSSGCommand *self) {
  return self->m_type;
}

//  writes the data member CommandType QSSGCommand::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_11QSSGCommand6m_type(QSSGCommand *self, CommandType value) {
  self->m_type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QSSGCommand *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGCommand *> *ritual_list_make_QSSGCommand_ptr() {
  return new QList<QSSGCommand *>();
}

//  void QList<QSSGCommand *>::append(const QSSGCommand * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGCommand_ptr(
    QList<QSSGCommand *> *self,
    QSSGCommand *element) {
  self->append(element);
}

//  qsizetype QList<QSSGCommand *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGCommand_ptr(
    const QList<QSSGCommand *> *self) {
  return self->size();
}

//  const QSSGCommand * &QList<QSSGCommand *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGCommand *ritual_list_at_QSSGCommand_ptr(
    const QList<QSSGCommand *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSSGCommand *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGCommand_ptr(QList<QSSGCommand *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGCommand, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGCommand() {
  return new QMetaType(QMetaType::fromType<QSSGCommand>());
}

//  the QMetaType of QList<QSSGCommand *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGCommand_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSSGCommand *>>());
}

//  the QMetaSequence of QList<QSSGCommand *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGCommand_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGCommand *>>());
}
