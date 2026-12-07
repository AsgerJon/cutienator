//  Written by hand on 2026-12-07, whole: the rituals of Qt's map of the
//  properties of a form by their names, 'QHash<QString, DomProperty *>'
//  (Qt's 'QAbstractFormBuilder::DomPropertyHash'), which
//  'QAbstractFormBuilder::propertyMap' gives and
//  'QAbstractFormBuilder::toolbarAreaFromDOMAttributes' takes.
//  RitualGenerator's MapExpert wrote no rituals of this map in the ritual
//  file of DomProperty, so they are here, in the shape it gives the maps
//  of text to objects by their address, as 'QHash<QString, QSvgNode *>'.
//  The cute class of the map is completed by
//  'QAbstractFormBuilder._createDomPropertyHash' of QtDesigner.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qhash.h>
#include <QtCore/qstring.h>
#include <iterator>

//  QHash<QString, DomProperty *>: QHash<QString, DomProperty *>()
extern "C" Q_DECL_EXPORT
QHash<QString, DomProperty *> *ritual_cute_dom_property_hash_make() {
  return new QHash<QString, DomProperty *>();
}

//  QHash<QString, DomProperty *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_hash_put(
    QHash<QString, DomProperty *> *self,
    const QString *key,
    DomProperty *value) {
  self->insert(*key, value);
}

//  QHash<QString, DomProperty *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_dom_property_hash_size(
    const QHash<QString, DomProperty *> *self) {
  return self->size();
}

//  QHash<QString, DomProperty *>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_property_hash_key(
    const QHash<QString, DomProperty *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, DomProperty *>: the value at a place
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_property_hash_value(
    const QHash<QString, DomProperty *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, DomProperty *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_property_hash_has(
    const QHash<QString, DomProperty *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, DomProperty *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_property_hash_get(
    const QHash<QString, DomProperty *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, DomProperty *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_property_hash_drop(
    QHash<QString, DomProperty *> *self) {
  delete self;
}
