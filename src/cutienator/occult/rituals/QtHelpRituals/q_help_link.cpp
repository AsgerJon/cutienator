//  Written by dev_tooling.RitualGenerator from the records of
//  QtHelp/qhelplink.h, Qt 6.12.0. Changes made here are lost.
#include <QtHelp/qhelplink.h>
#include <QtCore/qlist.h>

//  QHelpLink::~QHelpLink()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QHelpLinkD1Ev(QHelpLink *self) {
  delete self;
}

//  QList<QHelpLink>::QList()
extern "C" Q_DECL_EXPORT
QList<QHelpLink> *ritual_list_make_QHelpLink() {
  return new QList<QHelpLink>();
}

//  void QList<QHelpLink>::append(const QHelpLink &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHelpLink(
    QList<QHelpLink> *self,
    const QHelpLink *element) {
  self->append(*element);
}

//  qsizetype QList<QHelpLink>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHelpLink(const QList<QHelpLink> *self) {
  return self->size();
}

//  const QHelpLink &QList<QHelpLink>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QHelpLink *ritual_list_at_QHelpLink(
    const QList<QHelpLink> *self,
    long long index) {
  return new QHelpLink(self->at(index));
}

//  QList<QHelpLink>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHelpLink(QList<QHelpLink> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qstring.h>

//  QHelpLink::QHelpLink()
extern "C" Q_DECL_EXPORT
QHelpLink *ritual_ZN9QHelpLinkC1Ev() {
  return new QHelpLink();
}

//  QHelpLink::QHelpLink(const QHelpLink &other)
extern "C" Q_DECL_EXPORT
QHelpLink *ritual_ZN9QHelpLinkC1ERKS_(const QHelpLink *other) {
  return new QHelpLink(*other);
}

//  reads the data member QUrl QHelpLink::url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_9QHelpLink3url(QHelpLink *self) {
  return &self->url;
}

//  writes the data member QUrl QHelpLink::url
extern "C" Q_DECL_EXPORT
void ritual_set_9QHelpLink3url(QHelpLink *self, const QUrl *value) {
  self->url = *value;
}

//  reads the data member QString QHelpLink::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_9QHelpLink5title(QHelpLink *self) {
  return new QString(self->title);
}

//  writes the data member QString QHelpLink::title
extern "C" Q_DECL_EXPORT
void ritual_set_9QHelpLink5title(QHelpLink *self, const QString *value) {
  self->title = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHelpLink, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHelpLink() {
  return new QMetaType(QMetaType::fromType<QHelpLink>());
}

//  the QMetaType of QList<QHelpLink>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHelpLink() {
  return new QMetaType(QMetaType::fromType<QList<QHelpLink>>());
}

//  the QMetaSequence of QList<QHelpLink>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHelpLink() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHelpLink>>());
}
