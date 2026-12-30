/* Run with: cc -Isrc test/entity-lookup.c src/entity.c && ./a.out */
#include <assert.h>
#include "entity.h"

int
main(void)
{
    static const char amp[] = { '&', 'a', 'm', 'p', ';' };
    static const char long_name[4096] = "&amp;";
    const ENTITY* ent = entity_lookup(amp, sizeof(amp));

    assert(ent != NULL && ent->codepoints[0] == '&');
    assert(entity_lookup("&amp;more", 5) == ent);
    assert(entity_lookup("&amp", 4) == NULL);
    assert(entity_lookup("&a", 2) == NULL);
    assert(entity_lookup("", 0) == NULL);
    assert(entity_lookup("&amp;\0x", 7) == NULL);
    assert(entity_lookup(long_name, sizeof(long_name)) == NULL);
    return 0;
}
