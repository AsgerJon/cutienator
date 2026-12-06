//  Written by hand on 2026-12-06: the meta-object moc wrote for each
//  namespace of QtNetwork that Qt marks Q_NAMESPACE and cutienator has a
//  namespace object for ('QSsl'), as RitualGenerator's MetaTypeExpert writes
//  it for a class Qt marks Q_GADGET. No ritual file of a class holds these:
//  a namespace has none. QMetaEnum.fromType and QMetaObject.staticMetaObject
//  stand on them.
#include <QtCore/qobjectdefs.h>
#include <QtNetwork/qssl.h>

//  the meta-object moc wrote for the namespace QSsl
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSsl() {
  return &QSsl::staticMetaObject;
}
