//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/qqmlsa.h, Qt 6.12.0. Changes made here are lost.
#include <QtQmlCompiler/qqmlsa.h>
#include <QtCore/qstring.h>
#include <QtQmlCompiler/qqmlsasourcelocation.h>

//  DocumentEditPrivate *QQmlSA::DocumentEdit::d_func()
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEditPrivate *ritual_ZN6QQmlSA12DocumentEdit6d_funcEv(
    QQmlSA::DocumentEdit *self) {
  return self->d_func();
}

//  const DocumentEditPrivate *QQmlSA::DocumentEdit::d_func() const
extern "C" Q_DECL_EXPORT
const QQmlSA::DocumentEditPrivate *ritual_ZNK6QQmlSA12DocumentEdit6d_funcEv(
    const QQmlSA::DocumentEdit *self) {
  return self->d_func();
}

//  bool operator==(const DocumentEdit &lhs, const DocumentEdit &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlSAeqERKNS_12DocumentEditES2_(
    const QQmlSA::DocumentEdit *lhs,
    const QQmlSA::DocumentEdit *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const DocumentEdit &lhs, const DocumentEdit &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QQmlSAneERKNS_12DocumentEditES2_(
    const QQmlSA::DocumentEdit *lhs,
    const QQmlSA::DocumentEdit *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QQmlSA::DocumentEdit::DocumentEdit(const QString &filename, const
//      SourceLocation &location, const QString &replacement)
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEdit *ritual_ZN6QQmlSA12DocumentEditC1ERK7QStringRKNS_14SourceLocationES3_(
    const QString *filename,
    const QQmlSA::SourceLocation *location,
    const QString *replacement) {
  return new QQmlSA::DocumentEdit(*filename, *location, *replacement);
}

//  QQmlSA::DocumentEdit::DocumentEdit(const DocumentEdit &a0)
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEdit *ritual_ZN6QQmlSA12DocumentEditC1ERKS0_(
    const QQmlSA::DocumentEdit *a0) {
  return new QQmlSA::DocumentEdit(*a0);
}

//  QQmlSA::DocumentEdit::DocumentEdit(DocumentEdit &&a0)
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEdit *ritual_ZN6QQmlSA12DocumentEditC1EOS0_(
    QQmlSA::DocumentEdit *a0) {
  return new QQmlSA::DocumentEdit(std::move(*a0));
}

//  DocumentEdit &QQmlSA::DocumentEdit::operator=(const DocumentEdit &a0)
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEdit *ritual_ZN6QQmlSA12DocumentEditaSERKS0_(
    QQmlSA::DocumentEdit *self,
    const QQmlSA::DocumentEdit *a0) {
  return &(self->operator=(*a0));
}

//  DocumentEdit &QQmlSA::DocumentEdit::operator=(DocumentEdit &&a0)
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEdit *ritual_ZN6QQmlSA12DocumentEditaSEOS0_(
    QQmlSA::DocumentEdit *self,
    QQmlSA::DocumentEdit *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  QQmlSA::DocumentEdit::~DocumentEdit()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QQmlSA12DocumentEditD1Ev(QQmlSA::DocumentEdit *self) {
  delete self;
}

//  QString QQmlSA::DocumentEdit::filename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlSA12DocumentEdit8filenameEv(
    const QQmlSA::DocumentEdit *self) {
  return new QString(self->filename());
}

//  SourceLocation QQmlSA::DocumentEdit::location() const
extern "C" Q_DECL_EXPORT
QQmlSA::SourceLocation *ritual_ZNK6QQmlSA12DocumentEdit8locationEv(
    const QQmlSA::DocumentEdit *self) {
  return new QQmlSA::SourceLocation(self->location());
}

//  QString QQmlSA::DocumentEdit::replacement() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QQmlSA12DocumentEdit11replacementEv(
    const QQmlSA::DocumentEdit *self) {
  return new QString(self->replacement());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QQmlSA::DocumentEdit>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlSA::DocumentEdit> *ritual_list_make_QQmlSA__DocumentEdit() {
  return new QList<QQmlSA::DocumentEdit>();
}

//  void QList<QQmlSA::DocumentEdit>::append(const QQmlSA::DocumentEdit
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlSA__DocumentEdit(
    QList<QQmlSA::DocumentEdit> *self,
    const QQmlSA::DocumentEdit *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlSA::DocumentEdit>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlSA__DocumentEdit(
    const QList<QQmlSA::DocumentEdit> *self) {
  return self->size();
}

//  const QQmlSA::DocumentEdit &QList<QQmlSA::DocumentEdit>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlSA::DocumentEdit *ritual_list_at_QQmlSA__DocumentEdit(
    const QList<QQmlSA::DocumentEdit> *self,
    long long index) {
  return new QQmlSA::DocumentEdit(self->at(index));
}

//  QList<QQmlSA::DocumentEdit>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlSA__DocumentEdit(
    QList<QQmlSA::DocumentEdit> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlSA::DocumentEdit, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlSA_DocumentEdit() {
  return new QMetaType(QMetaType::fromType<QQmlSA::DocumentEdit>());
}

//  the QMetaType of QList<QQmlSA::DocumentEdit>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlSA__DocumentEdit() {
  return new QMetaType(QMetaType::fromType<QList<QQmlSA::DocumentEdit>>());
}

//  the QMetaSequence of QList<QQmlSA::DocumentEdit>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlSA__DocumentEdit() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlSA::DocumentEdit>>());
}
